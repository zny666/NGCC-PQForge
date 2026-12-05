"""Read-only independent BiT256 sealed evidence review; no native execution."""
import csv
import datetime
import hashlib
import json
import math
from pathlib import Path
import re
import statistics
import struct
import tarfile
import traceback

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/bit256-breadth-r08")
SEALED = LANE / "sealed"
OPT = "vendor/ngcc-opt-aarch64/sign-02"
CONFIG = OPT + "/implementation.json"
REF = "vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-256/"
Q = 7681
REPORT = {}


def load(path):
    return json.loads(Path(path).read_bytes())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha(path):
    with Path(path).open("rb") as file:
        h = hashlib.sha256()
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            h.update(chunk)
        return h.hexdigest()


def check(condition, detail):
    if not condition:
        raise AssertionError(detail)


def safe(root, relative):
    path = root / relative
    check(not Path(relative).is_absolute() and path.resolve().is_relative_to(root.resolve()), relative)
    return path


def patch_outputs():
    outputs = {}
    for block in (SEALED / "promotion.patch").read_bytes().split(b"diff --git ")[1:]:
        lines = block.split(b"\n")
        if lines[-1] == b"":
            lines.pop()
        plus = next(i for i, line in enumerate(lines) if line.startswith(b"+++ b/"))
        relative = lines[plus][6:].decode("ascii")
        check(relative.startswith(OPT + "/") and relative not in outputs, relative)
        original = [] if lines[plus - 1] == b"--- /dev/null" else safe(REPO, relative).read_bytes().splitlines(keepends=True)
        cursor, out, i = 0, [], plus + 1
        while i < len(lines):
            match = re.fullmatch(rb"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*", lines[i])
            check(match is not None, (relative, lines[i]))
            old_count, new_count = int(match[2] or b"1"), int(match[4] or b"1")
            start = int(match[1]) - (1 if old_count else 0)
            check(cursor <= start <= len(original), (relative, start))
            out.extend(original[cursor:start])
            check(len(out) == int(match[3]) - (1 if new_count else 0), (relative, "new hunk position"))
            cursor, consumed, added, i = start, 0, 0, i + 1
            while i < len(lines) and not lines[i].startswith(b"@@"):
                line = lines[i]
                check(line[:1] in (b"+", b"-", b" "), (relative, line))
                no_final = i + 1 < len(lines) and lines[i + 1] == b"\\ No newline at end of file"
                content = line[1:] + (b"" if no_final else b"\n")
                if line[:1] in (b"-", b" "):
                    check(cursor < len(original) and original[cursor] == content, (relative, cursor))
                    cursor += 1
                    consumed += 1
                if line[:1] in (b"+", b" "):
                    out.append(content)
                    added += 1
                i += 2 if no_final else 1
            check((consumed, added) == (old_count, new_count), (relative, "hunk counts"))
        out.extend(original[cursor:])
        outputs[relative] = b"".join(out)
    check(set(outputs) == {CONFIG, OPT + "/asm/butterfly256.S", OPT + "/glue/ntt256.c"}, "patch scope")
    return outputs


def manifests():
    binding = load(SEALED / "FINAL-BINDING.json")
    result = load(SEALED / "result.json")
    baseline = load(SEALED / "source/baseline.json")
    check(result["decision"] == binding["decision"] == "PROMOTE", "decision")
    check(result["candidate_id"] == binding["candidate_id"] == "sign-02", "identity")
    check(result["parameter"] == binding["parameter"] == "BiT-256", "parameter")
    check(result["sealed"] is True and binding["sealed"] is True, "seal")
    check(result["baseline_head"] == binding["baseline_head"] == baseline["head"] ==
          load(HERE / "baseline.json")["head"], "baseline head")
    for key, relative in (
        ("result_sha256", "result.json"), ("patch_sha256", "promotion.patch"),
        ("source_manifest_sha256", "manifests/source-manifest.json"),
        ("proof_manifest_sha256", "manifests/proof-manifest.json"),
        ("verification_sha256", "raw/seal-verification.json"),
    ):
        check(sha(SEALED / relative) == binding[key], relative)
    for key, expected in (
        ("reference_library_sha256", result["reference_library"]["sha256"]),
        ("candidate_library_sha256", result["candidate_library"]["sha256"]),
        ("runner_sha256", result["runner_sha256"]),
    ):
        check(binding[key] == expected, ("binding identity", key))
    source = load(SEALED / "manifests/source-manifest.json")
    proof = load(SEALED / "manifests/proof-manifest.json")
    for relative, expected in source.items():
        check(sha(safe(SEALED / "source", relative)) == expected, relative)
    for relative, expected in proof.items():
        check(sha(safe(SEALED, relative)) == expected, relative)
    actual_source = {str(p.relative_to(SEALED / "source")) for p in (SEALED / "source").rglob("*") if p.is_file()}
    actual_proof = {str(p.relative_to(SEALED)) for p in SEALED.rglob("*")
                    if p.is_file() and not p.is_relative_to(SEALED / "source")
                    and p.name not in ("proof-manifest.json", "FINAL-BINDING.json")}
    check(set(source) == actual_source and set(proof) == actual_proof, "manifest exhaustive coverage")
    check(len(source) == binding["source_files"] and len(proof) == binding["proof_files"], "manifest counts")
    REPORT.update(result_sha256=binding["result_sha256"], binding_sha256=sha(SEALED / "FINAL-BINDING.json"),
                  source_count=len(source), manifest_count=len(proof), baseline_HEAD=baseline["head"])
    return result, baseline


def closure(baseline, outputs):
    frozen = load(SEALED / "manifests/frozen-archive.json")
    # Stream every archived file; no extraction or writes to either input tree.
    seen = set()
    with tarfile.open(SEALED / "source/frozen-head.tar", "r|") as archive:
        for member in archive:
            if not member.isfile():
                continue
            check(member.name not in seen, ("duplicate archive member", member.name))
            seen.add(member.name)
            content = archive.extractfile(member).read()
            check(digest(content) == frozen[member.name], member.name)
            for side in ("installed", "candidate"):
                expected = outputs.get(member.name, content) if side == "candidate" else content
                check(safe(LANE / side / "project", member.name).read_bytes() == expected, (side, member.name))
    check(seen == set(frozen), "frozen archive coverage")
    for relative, expected in baseline["reference_hashes"].items():
        check(sha(safe(REPO, relative)) == expected, relative)
    for relative, expected in baseline["source_hashes"].items():
        if relative in frozen:
            check(frozen[relative] == expected, relative)
        else:
            check(Path(relative).name == ".DS_Store" or "/__pycache__/" in relative, relative)
    selected = load(SEALED / "raw/selected-source-manifest.json")
    dependencies = load(SEALED / "raw/dependency-manifest.json")
    check(all(selected[path] == dependencies[path] for path in set(selected) & set(dependencies)),
          "selected/dependency overlap")
    for path, expected in {**dependencies, **selected}.items():
        p = Path(path)
        snapshot = SEALED / "source/dependency-closure" / str(p).lstrip("/")
        if snapshot.is_file():
            check(sha(snapshot) == expected, str(snapshot))
        else:
            check(p.is_relative_to(LANE), ("missing external snapshot", path))
        if p.is_relative_to(LANE):
            check(sha(p) == expected, path)
    for relative, expected in load(SEALED / "source/runner-binding.json")["source"].items():
        check(sha(SEALED / "source/timing-source" / relative) == expected, relative)
    for relative in ("tools/arm_optimization.py", CONFIG, OPT + "/asm/butterfly.S", OPT + "/glue/ntt.c"):
        check(sha(REPO / relative) == frozen[relative], ("retained main", relative))
    accepted_path = LANE / "candidate/build/sign-02.build.json"
    accepted = load(accepted_path)
    check(accepted == load(SEALED / "raw/candidate-build/sign-02.build.json"), "accepted receipt sealed")
    check(accepted["parameters"] == ["BiT-256"] and accepted["build_exit"] == 0, "accepted build")
    check("-O2" in accepted["compile_flags"].split() and "-j1" in accepted["command"], "O2 jobs1")
    for relative, expected in accepted["inputs_sha256"].items():
        check(sha(Path(accepted["source_snapshot"]) / relative) ==
              sha(LANE / "candidate/project" / relative) ==
              sha(SEALED / "source" / relative) == expected, relative)
        check(digest(outputs[relative]) == expected if relative in outputs
              else frozen[relative] == expected == sha(REPO / relative), relative)
    old = load(REPO / CONFIG)
    new = json.loads(outputs[CONFIG])
    restored = dict(new)
    check(restored.pop("overrides") == {"BiT-256": {"replace": {"/ntt.c": "glue/ntt256.c"}}}, "256 override")
    check(restored["parameters"].pop() == "BiT-256" and restored["assembly"].pop() == "asm/butterfly256.S", "config append")
    check(restored == old, "retained128 config")
    for side in ("candidate", "installed"):
        commands = load(SEALED / "raw" / (side + "-compile-commands.json"))
        check(commands and all("-O2" in row["argv"] for row in commands), (side, "compile O2"))
    REPORT.update(accepted_build_path=str(accepted_path), accepted_overlay_sha256=accepted["inputs_sha256"],
                  patch_outputs_sha256={rel: digest(data) for rel, data in outputs.items()},
                  frozen_archive_files=len(frozen), dependency_count=len(dependencies),
                  selected_source_count=len(selected), retained_BiT128_exact=True)


def source_review(outputs):
    original = (REPO / REF / "ntt.c").read_bytes()
    glue = outputs[OPT + "/glue/ntt256.c"]
    for snippet in (
        b"void bit256_forward_block(int16_t *u, int16_t *v, int twiddle, int count, int reduce);\n"
        b"void bit256_inverse_block(int16_t *u, int16_t *v, int twiddle, int count, int reduce);\n\n",
        b"            if (t >= 8) {\n                bit256_forward_block(a + s, a + e, S, t, reduce_layer);\n"
        b"                continue;\n            }\n",
        b"            if (t >= 8) {\n                bit256_inverse_block(a + s, a + e, S, t, reduce_layer);\n"
        b"                s += 2 * t;\n                continue;\n            }\n",
    ):
        check(glue.count(snippet) == 1, snippet)
        glue = glue.replace(snippet, b"")
    check(glue == original, "all reference source tokens AND raw bytes restored")
    asm = outputs[OPT + "/asm/butterfly256.S"].decode("ascii")
    asm = re.sub(r"/\*.*?\*/|//[^\n]*", "", asm, flags=re.S)
    compact = lambda text: re.sub(r"\s+", "", text)
    macros = dict(re.findall(r"\.macro (\w+)(?: reg)?\n(.*?)\.endm", asm, re.S))
    expected = {
        "mont": r"""
            smull v16.4s, v1.4h, v2.4h
            smull2 v17.4s, v1.8h, v2.8h
            mul v18.8h, v1.8h, v2.8h
            mul v18.8h, v18.8h, v3.8h
            umull v19.4s, v18.4h, v4.4h
            umull2 v20.4s, v18.8h, v4.8h
            sshr v16.4s, v16.4s, #16
            sshr v17.4s, v17.4s, #16
            ushr v19.4s, v19.4s, #16
            ushr v20.4s, v20.4s, #16
            sub v16.4s, v16.4s, v19.4s
            sub v17.4s, v17.4s, v20.4s
            xtn v1.4h, v16.4s
            xtn2 v1.8h, v17.4s
            sshr v18.8h, v1.8h, #15
            and v18.16b, v18.16b, v4.16b
            add v1.8h, v1.8h, v18.8h
            sshr v18.8h, v1.8h, #15
            and v18.16b, v18.16b, v4.16b
            add v1.8h, v1.8h, v18.8h
        """,
        "reduce": r"""
            sub \reg\().8h, \reg\().8h, v5.8h
            sshr v18.8h, \reg\().8h, #15
            and v18.16b, v18.16b, v5.16b
            add \reg\().8h, \reg\().8h, v18.8h
            sub \reg\().8h, \reg\().8h, v4.8h
            sshr v18.8h, \reg\().8h, #15
            and v18.16b, v18.16b, v4.16b
            add \reg\().8h, \reg\().8h, v18.8h
        """,
        "constants": "dup v2.8h,w2\nmov w5,#57857\ndup v3.8h,w5\nmov w5,#7681\ndup v4.8h,w5\nadd v5.8h,v4.8h,v4.8h",
    }
    check(set(macros) == set(expected), "assembly macro set")
    for name in expected:
        check(compact(macros[name]) == compact(expected[name]), ("exact instruction semantics", name))
    residual = re.sub(r"\.macro (\w+)(?: reg)?\n.*?\.endm", "", asm, flags=re.S)
    for direction in ("forward", "inverse"):
        body = re.search(r"SYM\(bit256_" + direction + r"_block\):\n(.*?)\n\s*ret", asm, re.S).group(1)
        start = "constants\n1:\nldr q0,[x0]\nldr q1,[x1]\n"
        middle = ("mont\nsub v6.8h,v0.8h,v1.8h\nadd v6.8h,v6.8h,v4.8h\nadd v0.8h,v0.8h,v1.8h\n"
                  "cbz w4,2f\nreduce v0\nreduce v6\n" if direction == "forward" else
                  "sub v6.8h,v0.8h,v1.8h\nadd v6.8h,v6.8h,v5.8h\nadd v0.8h,v0.8h,v1.8h\n"
                  "mov v1.16b,v6.16b\nmont\ncbz w4,2f\nreduce v0\n")
        end = "2:\nstr q0,[x0],#16\nstr q" + ("6" if direction == "forward" else "1") + ",[x1],#16\nsubs w3,w3,#8\nb.ne 1b"
        check(compact(body) == compact(start + middle + end), ("leaf", direction))
        residual = residual.replace("SYM(bit256_" + direction + "_block):\n" + body + "\n    ret", "")
    check(compact(residual) == compact("""
        #ifdef __APPLE__
        #define SYM(x) _##x
        #else
        #define SYM(x) x
        #endif
        .text
        .p2align 4
        .globl SYM(bit256_forward_block)
        .p2align 4
        .globl SYM(bit256_inverse_block)
        #ifndef __APPLE__
        .section .note.GNU-stack,"",%progbits
        #endif
    """), "whole assembly tokens including directives/labels")
    check(set(re.findall(r"\b[wx](\d+)\b", asm)) <= set(map(str, range(6))), "GPR ABI")
    check(set(map(int, re.findall(r"\b[vq](\d+)\b", asm))) <= {*range(7), *range(16, 21)}, "SIMD ABI")
    check(not re.search(r"\b(sp|bl|blr)\b", asm), "leaf stack/calls")
    check((57857 * Q) % 65536 == 1 and 65536 * 900 % Q == 1, "Montgomery constants")
    check(4 * Q < 32768 and 4 * Q * Q < 2**31, "integer ranges")
    # Interval reasoning only, not an exhaustive Python arithmetic oracle.
    check(-(4 * Q * Q // 65536) - Q > -2 * Q and 4 * Q * Q // 65536 < Q, "quotient narrowing/corrections")
    REPORT["source_review"] = {
        "status": "PASS", "reference_restored_byte_exact": True,
        "forward_counts": [256, 128, 64, 32, 16, 8, 4, 2],
        "inverse_counts": [2, 4, 8, 16, 32, 64, 128, 256],
        "forward_reduction_layers": [3, 6, 8], "inverse_reduction_layers": [2, 4, 6],
        "range": "u/sums/differences <4q=30724; products <4q^2 <INT32_MAX; signed product high and unsigned radix high, two fixed q corrections; radix65536/q7681/Rinv900",
        "abi": "x0-x5/v0-v6/v16-v20 caller-saved only; leaf/no stack/no x18; two-byte alignment; disjoint u/v; 16-byte loads/stores; public count/reduce branches; positive multiple-of-eight counts",
        "scope": "Exact reference bytes except two declarations and t>=8 dispatches. Tables, scalar tails, inverse scaling, incomplete zeta/-zeta basemul, dot3 and lift unchanged.",
    }


def kat_and_api(result):
    kats = [SEALED / "raw" / ("kat-" + side) / "KAT_SIG_BiT-256.txt" for side in ("installed", "candidate")]
    raw = kats[0].read_bytes()
    check(raw == kats[1].read_bytes() and digest(raw) == result["correctness"]["kat_sha256"], "KAT bytes")
    records = re.split(rb"(?m)^Count = ", raw)[1:]
    check(len(records) == 100, "KAT 100")
    for index, record in enumerate(records):
        fields = dict(re.findall(rb"(?m)^(\w+) = ([^\r\n]*)", b"Count = " + record))
        check(int(fields[b"Count"]) == index, ("KAT count", index))
        for name, size in ((b"PK", 2528), (b"SK", 3392), (b"Sn", 2976), (b"Seed", 64), (b"M", None)):
            length = int(fields[name + b"_Len"])
            check(size is None or length == size, ("KAT length", index, name))
            check(len(fields[name]) == 2 * length and re.fullmatch(rb"[0-9A-F]*", fields[name]) is not None,
                  ("KAT full bytes", index, name))
    transcript = (SEALED / "raw/api-transcript.bin").read_bytes()
    check(transcript == (SEALED / "raw/api-transcript-sanitized.bin").read_bytes(), "sanitized transcript exact")
    check(digest(transcript) == result["correctness"]["api_transcript_sha256"], "transcript hash")
    cursor = 0
    def take(n):
        nonlocal cursor
        chunk = transcript[cursor:cursor + n]
        check(len(chunk) == n, ("transcript truncated", cursor))
        cursor += n
        return chunk
    for case in range(12):
        take(2528)
        take(3392)
        take(165)
        take(2976)
        state = take(165)
        check(take(165) == state, ("verify state", case))
        for failure in range(20):
            check(struct.unpack("<ii", take(8)) == (-1, -1), ("failure return", case, failure))
            value = 0 if failure == 7 else 999
            check(struct.unpack("<QQ", take(16)) == (value, value), ("failure length", case, failure))
            check(take(165) == state, ("failure state unchanged", case, failure))
            take(64)
            state = take(165)
    check(cursor == len(transcript) == 213012, "transcript full consumption")
    full = load(SEALED / "raw/full-binding.json")
    check(full["status"] == "PASS" and full["sizes"] == {"pk": 2528, "sk": 3392, "sig": 2976}, "fullAPI status")
    check(len(full["records"]) == full["exact_full_records"] == 46, "46 full records")
    checksums = []
    for i, record in enumerate(full["records"]):
        check(record["case"] == i, ("API index", i))
        for name, size in (("seed", 48), ("pk", 2528), ("sk", 3392), ("signature", 2976),
                           ("keygen_drng", 165), ("sign_drng", 165), ("verify_drng", 165),
                           ("post_verify_probe", 64), ("probe_state", 165)):
            check(len(bytes.fromhex(record[name])) == size, ("fullAPI bytes", i, name))
        check(record["sign_drng"] == record["verify_drng"], ("fullAPI verify state", i))
        length = 56 if i < 30 else (0, 1, 7, 15, 16, 31, 32, 55, 56, 63, 64, 127, 128, 255, 256, 1024)[i - 30]
        seed = bytes((j + (i >> ((j % 8) * 8))) & 255 for j in range(48)) if i < 30 else bytes((j * 7 + i * 19) & 255 for j in range(48))
        message = bytes(range(56)) if i < 30 else bytes((j * 13 + i) & 255 for j in range(length))
        check(bytes.fromhex(record["seed"]) == seed and bytes.fromhex(record["message"]) == message, ("API inputs", i))
        if i < 30:
            changed = bytes([message[0] ^ 128]) + message[1:]
            value = 14695981039346656037
            for data in (bytes.fromhex(record["pk"]), changed, bytes.fromhex(record["signature"]), b""):
                for byte in len(data).to_bytes(8, "little") + data:
                    value = ((value ^ byte) * 1099511628211) & ((1 << 64) - 1)
            checksums.append(f"{value:016x}")
    check(checksums == full["public_case_fnv1a64"] and full["formal_checksum_samples_bound"] == 180, "all fullrecord checksums")
    arithmetic = full["arithmetic"]
    check((arithmetic["vectors"], arithmetic["full_transform_checks"], arithmetic["incomplete_basemul_checks"]) ==
          (128, 512, 256), "archived integer coverage")
    check(len(arithmetic["cadence"]) == 256, "integer cadence records")
    for entry in arithmetic["cadence"]:
        check(len(entry["stages"]) == 8, "eight layers")
        lazy = 0
        for stage, item in enumerate(entry["stages"], 1):
            inverse = entry["inverse"]
            m = 2 ** (9 - stage) if inverse else 2 ** (stage - 1)
            t = 2 ** stage if inverse else 2 ** (9 - stage)
            reduced = stage in ((2, 4, 6) if inverse else (3, 6, 8))
            lazy += 1
            bound = Q if reduced else (4 * Q if inverse else (lazy + 1) * Q)
            check((item["m"], item["t"], item["reduce"]) == (m, t, reduced) and 0 <= item["max"] < bound,
                  ("cadence", entry["case"], stage))
            lazy = 0 if reduced else lazy
    for name in ("api-parity", "sanitized-api-parity", "oracle-plain", "oracle-asan-ubsan", "full-binding"):
        check(load(SEALED / "raw" / (name + ".exit.json"))["exit"] == 0, name)
        log = (SEALED / "raw" / (name + ".log")).read_text()
        check("PASS" in log, (name, "PASS receipt"))
    for side in ("installed", "candidate"):
        check(load(SEALED / "raw" / ("kat-" + side + ".exit.json"))["exit"] == 2, "KAT NOKAT")
    REPORT.update(kat_records_per_side=100, kat_sha256=digest(raw), kat_bytes_per_side=len(raw),
                  kat_scope="100 complete generated records per side, every length/hex field and full file compared; official vectors not compared; exit2/NOKAT.",
                  api_transcript_sha256=digest(transcript), api_transcript_bytes=len(transcript),
                  api_full_records=46, formal_checksums_bound=180,
                  api_static_review="Transcript fully decoded:12 pk/sk/signatures, DRNG165, 240 rc=-1/output-length/failure-state/probe transitions; fullrecords46 sizes/seeds/messages/states, 30 FNV recomputed; no native rerun.")
    return checksums, full


def stats(values):
    ordered = sorted(values)
    position = .95 * (len(values) - 1)
    low, high = math.floor(position), math.ceil(position)
    return dict(samples=len(values), mean_us=statistics.mean(values) / 1000,
                median_us=statistics.median(values) / 1000, stdev_us=statistics.stdev(values) / 1000,
                p95_us=(ordered[low] + (ordered[high] - ordered[low]) * (position - low)) / 1000,
                min_us=min(values) / 1000, max_us=max(values) / 1000)


def timing(result, checksums, full):
    samples = {side: {clock: [] for clock in ("wall", "cpu")} for side in ("installed", "candidate")}
    hashes, rows = {}, []
    libraries = {side: {"path": str(SEALED / result[key]["path"]), "sha256": result[key]["sha256"]}
                 for side, key in (("installed", "reference_library"), ("candidate", "candidate_library"))}
    for side, library in libraries.items():
        check(sha(library["path"]) == library["sha256"], side)
        original = (LANE / "installed/prefix/lib/pqforge/modules/sign-02/lib/libBiT-256.so" if side == "installed"
                    else LANE / "candidate/build/modules/sign-02/lib/libBiT-256.so")
        check(sha(original) == full["libraries"][str(original)] == library["sha256"], ("original library", side))
        for batch in range(3):
            path = SEALED / "raw" / f"formal-{side}-{batch}.json"
            data = load(path)
            check(sha(path) == sha(LANE / path.name), ("original raw", path.name))
            hashes[str(path)] = sha(path)
            check(load(path.with_suffix(".exit.json"))["exit"] == 0, path.name)
            check(load(path.with_suffix(".command.json"))["argv"] ==
                  [str(LANE / "timing-runner"), "speed-cpu", str(original), "30", str(LANE / path.name), "56"],
                  ("timing argv", path.name))
            expected = dict(id="sign-02", instance="BiT-256", validation="pass", complete=True, samples=30,
                            unit="ns", worker_threads=1, message_bytes=56, scope="pqforge-reference-api",
                            seed_schedule="original-48-byte-sample-index-v1",
                            actual_backend="Reference_Implementation" if side == "installed" else "AArch64_Assembly",
                            cpu_timer="CLOCK_PROCESS_CPUTIME_ID")
            check(all(data.get(k) == v for k, v in expected.items()), ("timing metadata", path.name))
            check(data["public_case_fnv1a64"] == checksums, ("fullrecord timing binding", path.name))
            for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
                check(len(data[key]) == 30, ("timing count", path.name))
                for sample in data[key]:
                    check(set(sample) == {"keygen", "sign", "verify"} and
                          all(type(v) in (int, float) and math.isfinite(v) and v > 0 for v in sample.values()), path.name)
                samples[side][clock].extend(data[key])
            for i in range(30):
                row = dict(side=side, batch=str(batch), sample=str(i), checksum=checksums[i])
                for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
                    for op, value in data[key][i].items():
                        row[clock + "_" + op + "_ns"] = float(value)
                    row[clock + "_e2e_ns"] = sum(data[key][i].values())
                rows.append(row)
    with (SEALED / "raw/operation-samples.csv").open() as file:
        recorded = list(csv.DictReader(file))
    check(len(recorded) == len(rows) == 180, "CSV all samples")
    for actual, expected in zip(recorded, sorted(rows, key=lambda r: (int(r["batch"]), r["side"] != "installed", int(r["sample"])))):
        for key, value in expected.items():
            check(float(actual[key]) == value if key.endswith("_ns") else actual[key] == value, ("CSV", key))
    summary = {}
    operation_stats = load(SEALED / "operation-statistics.json")
    for clock in ("wall", "cpu"):
        summary[clock] = {}
        for side in samples:
            check(len(samples[side][clock]) == 90, "all90")
            summary[clock][side] = {op: stats([sum(r.values()) if op == "end_to_end" else r[op]
                                             for r in samples[side][clock]])
                                    for op in ("keygen", "sign", "verify", "end_to_end")}
            for op in ("keygen", "sign", "verify"):
                archived = operation_stats[side][clock][op]
                check(archived["count"] == 90, ("operation stats count", side, clock, op))
                for name in ("mean", "median"):
                    check(math.isclose(summary[clock][side][op][name + "_us"] * 1000,
                                       archived[name + "_ns"], abs_tol=1e-8),
                          ("operation stats", side, clock, op, name))
        summary[clock]["e2e_reduction_percent"] = {}
        for name in ("mean", "median"):
            reduction = 100 * (1 - summary[clock]["candidate"]["end_to_end"][name + "_us"] /
                               summary[clock]["installed"]["end_to_end"][name + "_us"])
            summary[clock]["e2e_reduction_percent"][name] = reduction
            check(math.isclose(reduction, result["performance"][clock][name + "_reduction_percent"], abs_tol=1e-11), "result reduction")
            for side, label in (("installed", "reference"), ("candidate", "candidate")):
                check(math.isclose(summary[clock][side]["end_to_end"][name + "_us"] * 1000,
                                   result["performance"][clock][label][name + "_ns"], abs_tol=1e-8), "result stats")
    check(all(v >= 1 for v in summary["wall"]["e2e_reduction_percent"].values()) and
          all(v > 0 for v in summary["cpu"]["e2e_reduction_percent"].values()), "E2E thresholds")
    install = load(SEALED / "raw/install-receipt.json")
    check(install["exact_installed_bytes"] is True and sha(install["built"]) == sha(install["installed"]) ==
          install["sha256"] == libraries["installed"]["sha256"], "CMake install bytes")
    check(sha(SEALED / "libraries/timing-runner") == sha(LANE / "timing-runner") == result["runner_sha256"], "runner bytes")
    REPORT.update(statistics=summary, raw_sha256=hashes, libraries=libraries, parent_timing_gate="PASS",
                  all_public_checksums_equal=True, samples_per_side=90, paired_batches=3, samples_per_batch=30,
                  message_bytes=56, operations=["keygen", "sign", "verify"],
                  p95_method="linear interpolation at 0.95*(n-1); sample standard deviation")


def main():
    result, baseline = manifests()
    outputs = patch_outputs()
    check((SEALED / "promotion.patch").read_bytes() == (LANE / "promotion.patch").read_bytes(), "patch sealed/original")
    closure(baseline, outputs)
    source_review(outputs)
    checksums, full = kat_and_api(result)
    timing(result, checksums, full)
    REPORT.update(candidate_id="sign-02", parameter="BiT-256", decision="PROMOTE",
                  parent_source_gate="PASS", parent_evidence_gate="PASS",
                  parent_correctness_gate="PENDING_NATIVE_PARENT", status="PASS",
                  review_script_sha256=sha(Path(__file__)), sealed_path=str(SEALED),
                  code_review=dict(status="PASS", findings=[],
                                   method="Independent manual second pass; full assembly instructions/directives, C restoration bytes, ABI/ranges, harness/transcript and all timing bindings; no subagents."),
                  limitations=result["limitations"] + [
                      "Independent parent work here is static only: no build, dlopen, native execution, timing or computational integer Python oracle.",
                      "Archived native/API/sanitizer/integer PASS receipts are bound and structurally checked, not independently re-executed; fullrecords contain one parity-checked side, not two independent records.",
                      "Parent ordinary O2 build plus independent fullAPI/integer remain the main agent's responsibility.",
                      "External tool/SDK/dependency bytes are verified in sealed snapshots; current external filesystem identities not reread outside the authorized REPO/lane.",
                      "Hashes prove internal binding, not authenticated provenance; frozen runner binary is not rebuilt from its source in this static review.",
                  ])


if __name__ == "__main__":
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    log_path = HERE / ("bit256-parent-review-" + stamp + ".log")
    try:
        main()
    except Exception:
        error = traceback.format_exc()
        log_path.write_text(error)
        with (HERE / "bit256-parent-review-errors.jsonl").open("a") as file:
            file.write(json.dumps(dict(at=stamp, log=str(log_path), error=error)) + "\n")
        REPORT.update(status="ERROR", decision="HOLD", parent_correctness_gate="PENDING_NATIVE_PARENT",
                      error_log=str(log_path), error=error)
    else:
        log_path.write_text(json.dumps(dict(status="PASS", manifest_count=REPORT["manifest_count"],
                                           wall=REPORT["statistics"]["wall"]["e2e_reduction_percent"],
                                           cpu=REPORT["statistics"]["cpu"]["e2e_reduction_percent"]), indent=2) + "\n")
    REPORT["review_log"] = str(log_path)
    (HERE / "bit256-parent-review.json").write_text(json.dumps(REPORT, indent=2) + "\n")
    print(log_path.read_text())
    raise SystemExit(0 if REPORT["status"] == "PASS" else 1)
