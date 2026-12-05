"""Read-only independent TSUOV256 parent audit; no native calls or subprocesses."""
import datetime
import hashlib
import json
import math
from pathlib import Path
import re
import shlex
import statistics
import struct
import sys
import traceback

SUP = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/tsuov256-breadth-r08")
OVERLAY = "vendor/ngcc-opt-aarch64/sign-31/"
REF = "vendor/ngcc/sign-31/Implementations/Digital_Signature-TSUOV-x86-Reference_Implementation/API_PKC/Implementations/Reference_Implementation/TSUOV_256/"
HASH_CACHE = {}


def load(path):
    return json.loads(Path(path).read_bytes())


def sha(path):
    path = Path(path)
    if path not in HASH_CACHE:
        h = hashlib.sha256()
        with path.open("rb") as f:
            for block in iter(lambda: f.read(1048576), b""):
                h.update(block)
        HASH_CACHE[path] = h.hexdigest()
    return HASH_CACHE[path]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def tokens(data):
    text = data.decode("latin1") if isinstance(data, bytes) else data
    text = re.sub(r"/\*.*?\*/|//[^\n]*", "", text, flags=re.S)
    return re.findall(r'[A-Za-z_]\w*|0[xX][0-9a-fA-F]+[uUlL]*|\d+[uUlL]*|[^\s]', text)


def exact_patch():
    outputs = {}
    for block in (LANE / "promotion.patch").read_bytes().split(b"diff --git ")[1:]:
        lines = block.split(b"\n")
        assert lines.pop() == b""
        plus = next(i for i, line in enumerate(lines) if line.startswith(b"+++ b/"))
        rel = lines[plus][6:].decode()
        assert rel.startswith(OVERLAY) and ".." not in Path(rel).parts
        assert rel not in outputs
        before = LANE / "installed/project" / rel
        if lines[plus - 1] == b"--- /dev/null":
            assert not before.exists() and not (REPO / rel).exists()
            original = []
        else:
            assert lines[plus - 1] == b"--- a/" + rel.encode()
            assert before.read_bytes() == (REPO / rel).read_bytes()
            original = before.read_bytes().splitlines(keepends=True)
        cursor, out, i = 0, [], plus + 1
        while i < len(lines):
            m = re.fullmatch(rb"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*", lines[i])
            assert m, (rel, lines[i])
            start = max(0, int(m[1]) - 1)
            assert cursor <= start <= len(original)
            out.extend(original[cursor:start])
            assert len(out) == max(0, int(m[3]) - 1), (rel, "new hunk position")
            cursor, consumed, added, i = start, 0, 0, i + 1
            while i < len(lines) and not lines[i].startswith(b"@@"):
                line = lines[i]
                assert line[:1] in (b"+", b"-", b" ")
                no_final = i + 1 < len(lines) and lines[i + 1] == b"\\ No newline at end of file"
                content = line[1:] + (b"" if no_final else b"\n")
                if line[:1] in (b"-", b" "):
                    assert cursor < len(original) and original[cursor] == content, (rel, cursor)
                    cursor += 1
                    consumed += 1
                if line[:1] in (b"+", b" "):
                    out.append(content)
                    added += 1
                i += 2 if no_final else 1
            assert consumed == int(m[2] or b"1") and added == int(m[4] or b"1")
        out.extend(original[cursor:])
        outputs[rel] = b"".join(out)
    assert len(outputs) == 10
    assert set(outputs) == set(load(LANE / "patch-files.json")["changed_files"])
    return outputs


def manifests(report):
    baseline, result = load(SUP / "baseline.json"), load(LANE / "result.json")
    binding, proof, source = [load(LANE / name) for name in
        ("FINAL-BINDING.json", "proof-manifest.json", "source-manifest.json")]
    assert result["id"] == "sign-31" and result["parameter"] == "TSUOV_256"
    assert result["decision"] == binding["decision"] == "PROMOTE"
    assert binding["sealed"] and result["sealed"]
    assert baseline["head"] == result["baseline_head"] == binding["baseline_head"] == source["baseline_head"]
    for manifest in (binding["files"], proof["files"]):
        for rel, expected in manifest.items():
            assert sha(LANE / rel) == expected, ("manifest", rel)
    for rel, item in source["files"].items():
        assert sha(LANE / item["snapshot"]) == item["sha256"], ("snapshot", rel)
        original = Path(rel) if Path(rel).is_absolute() else LANE / rel
        assert sha(original) == item["sha256"], ("original source/dependency", rel)
    for item in source["tools"].values():
        assert Path(item["resolved"]).is_absolute()
        assert sha(item["resolved"]) == item["sha256"], ("tool", item["resolved"])
    for dep in source["dependencies"]:
        assert dep["dependencies"]
        assert all(name in source["files"] for name in dep["dependencies"])
        if "cwd" in dep:
            parsed = shlex.split((LANE / (dep["name"] + ".log")).read_text().replace("\\\n", " "))
            assert parsed.pop(0) == "proof:"
            paths = [(Path(dep["cwd"]) / p).resolve() for p in parsed if p != "proof:"]
            names = [str(p.relative_to(LANE)) if p.is_relative_to(LANE) else str(p) for p in paths]
            assert names == dep["dependencies"], ("dependency closure", dep["name"])
        else:
            parsed = shlex.split((LANE / dep["name"]).read_text().replace("\\\n", " "))
            assert parsed.pop(0).endswith(":")
            paths = [Path(p).resolve() for p in parsed]
            names = [str(p.relative_to(LANE)) if p.is_relative_to(LANE) else str(p) for p in paths]
            assert names == dep["dependencies"]
    for rel, expected in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == expected, ("baseline reference", rel)
    for side, item in source["libraries"].items():
        assert Path(item["path"]).is_absolute()
        assert sha(item["path"]) == item["sha256"] == binding["libraries"][side]
    runner = source["runner"]
    assert runner == load(LANE / "runner-freeze.json")
    assert sha(LANE / "timing-runner") == runner["runner"]
    assert sha(LANE / "timing-source/tools/ngcc_runner.c") == runner["source"]
    assert sha(runner["libpqforge"]) == runner["libpqforge_sha256"]
    report.update(baseline_HEAD=baseline["head"], result_sha256=sha(LANE / "result.json"),
        libraries=source["libraries"], manifest_count=len(proof["files"]),
        source_count=len(source["files"]), dependency_count=len(source["dependencies"]),
        tools=source["tools"], final_binding_sha256=sha(LANE / "FINAL-BINDING.json"),
        proof_manifest_sha256=sha(LANE / "proof-manifest.json"),
        source_manifest_sha256=sha(LANE / "source-manifest.json"))
    return baseline, result, source


def source_gate(report, baseline):
    patch = exact_patch()
    accepted_path = LANE / "candidate/build/sign-31.build.json"
    accepted = load(accepted_path)
    assert accepted["build_exit"] == 0 and accepted["parameters"] == ["TSUOV_256"]
    assert accepted["modules"][0]["sha256"] == report["libraries"]["candidate"]["sha256"]
    assert set(patch) <= set(accepted["inputs_sha256"])
    for rel, expected in accepted["inputs_sha256"].items():
        assert sha(Path(accepted["source_snapshot"]) / rel) == expected
        assert sha(LANE / "candidate/project" / rel) == expected
        if rel in patch:
            assert digest(patch[rel]) == expected, ("patch vs accepted", rel)
        else:
            assert sha(REPO / rel) == expected == baseline["source_hashes"][rel]
    preserved = load(LANE / "reference-preservation.json")
    assert preserved["baseline_head"] == report["baseline_HEAD"]
    assert sha(LANE / "head.tar") == preserved["archive_sha256"]
    for group in ("reference_files", "prior_overlay_files"):
        for rel, expected in preserved[group].items():
            assert sha(REPO / rel) == sha(LANE / "installed/project" / rel) == expected
            if not rel.endswith("/implementation.json"):
                assert sha(LANE / "candidate/project" / rel) == expected
    config_rel = OVERLAY + "implementation.json"
    old, new = load(REPO / config_rel), json.loads(patch[config_rel])
    assert new["parameters"] == ["TSUOV_128", "TSUOV_256"]
    retained = dict(new)
    retained["parameters"] = ["TSUOV_128"]
    retained["assembly"] = new["assembly"][:-1]
    retained["overrides"] = {"TSUOV_128": new["overrides"]["TSUOV_128"]}
    assert retained == old
    assert new["assembly"][-1] == "asm/dot4_256.S"
    assert new["overrides"]["TSUOV_256"] == {"replace": {"tsuov_core.c": "glue/TSUOV_256/tsuov_core.c"}}
    for rel, data in patch.items():
        if rel.endswith(".h"):
            assert data == (REPO / REF / Path(rel).name).read_bytes(), ("exact header", rel)
    original = (REPO / REF / "tsuov_core.c").read_text()
    updated = patch[OVERLAY + "glue/TSUOV_256/tsuov_core.c"].decode()
    guard = """#if TSUOV_VARIANT != 256 || TSUOV_q != 31 || TSUOV_L != 2 || TSUOV_V != 114 || TSUOV_N != 119
#error "This overlay is specific to TSUOV_256"
#endif
extern void pqf_tsuov256_dot4(const uint8_t *, const uint8_t *,
                             const uint8_t *, const uint8_t *, size_t, uint32_t *);
"""
    assert updated.count(guard) == 1
    updated = updated.replace(guard, "")
    matrix_new = """uint32_t sums[4];
            pqf_tsuov256_dot4(A_ptr0, A_ptr1, &B[j * 2 * A_colsPADDED],
                             &B[j * 2 * A_colsPADDED + A_colsPADDED],
                             (size_t)A_colsPADDED, sums);
            uint32_t acc00 = sums[0], acc11 = sums[1], acc01 = sums[2], acc10 = sums[3];"""
    matrix_old = """uint32_t acc00 = 0, acc11 = 0, acc01 = 0, acc10 = 0;
            for (int k = 0; k < A_colsPADDED; k++) {
                acc00 += (uint32_t)A_ptr0[k] * B[j * 2 * A_colsPADDED + k];
                acc11 += (uint32_t)A_ptr1[k] * B[j * 2 * A_colsPADDED + A_colsPADDED + k];
                acc01 += (uint32_t)A_ptr0[k] * B[j * 2 * A_colsPADDED + A_colsPADDED + k];
                acc10 += (uint32_t)A_ptr1[k] * B[j * 2 * A_colsPADDED + k];
            }"""
    vector_new = """uint32_t sums[4];
        pqf_tsuov256_dot4(V_ptr0, V_ptr1, M_col_j0, M_col_j1,
                         (size_t)V_colsPADDED, sums);
        uint32_t acc00 = sums[0], acc11 = sums[1], acc01 = sums[2], acc10 = sums[3];"""
    vector_old = """for (int k = 0; k < V_colsPADDED; k++) {
            acc00 += (uint32_t)V_ptr0[k] * M_col_j0[k];
            acc11 += (uint32_t)V_ptr1[k] * M_col_j1[k];
            acc01 += (uint32_t)V_ptr0[k] * M_col_j1[k];
            acc10 += (uint32_t)V_ptr1[k] * M_col_j0[k];
        }"""
    assert updated.count(matrix_new) == updated.count(vector_new) == 1
    updated = updated.replace(matrix_new, matrix_old).replace(vector_new, vector_old)
    marker = "        const uint8_t *M_col_j0"
    assert updated.count(marker) == 1
    updated = updated.replace(marker, "        uint32_t acc00 = 0, acc11 = 0, acc01 = 0, acc10 = 0;\n" + marker)
    assert tokens(updated) == tokens(original), "Entire restored core token stream differs from reference"
    calls = re.findall(r"(?:MATRIX_mul_MATRIX|VECTOR_mul_MATRIX)\((.*?)\);",
                       original[original.index("static void vector_add("):], re.S)
    assert len(calls) == 6
    assert all("TSUOV_N" in call or "TSUOV_V" in call for call in calls)
    params = (REPO / REF / "tsuov_params.h").read_text()
    branch = params.split("#elif (TSUOV_VARIANT == 256)", 1)[1].split("#elif", 1)[0]
    for key, value in {"V": 114, "O": 5, "L": 2, "k": 16, "m1": 114, "m2": 160}.items():
        assert re.search(r"#define TSUOV_" + key + r"\s+" + str(value) + r"\b", branch)
    assert (114 + 31) & ~31 == 128 and (119 + 31) & ~31 == 128
    assert 255 * 255 <= 65535 and 2 * 255 * 255 > 65535
    assert 128 * 255 * 255 * 4 == 33292800 < 2**32
    report.update(patch_outputs_sha256={rel: digest(data) for rel, data in patch.items()},
        accepted_overlay_sha256=accepted["inputs_sha256"], accepted_build_path=str(accepted_path),
        accepted_build_sha256=sha(accepted_path), preserved_TSUOV128=True,
        source_review="Whole restored core token stream equals reference: only two four-dot loops plus parameter guard/declaration differ. Seven headers exact. TSUOV128 source/config preserved.",
        arithmetic_review={
            "sum_order": ["a0*b0", "a1*b1", "a0*b1", "a1*b0"],
            "Fql_combination": ["(sum0+3*sum1)%31", "(sum2+sum3)%31"],
            "padding_bytes": 128, "all_six_call_sites_preserved": True,
            "full_byte_product_max": 65025, "widened_pair_max": 130050,
            "lane_max_at_128": 2080800, "dot_max_at_128": 8323200,
            "weighted_max_at_128": 33292800,
            "equivalence": "Unsigned widening then modular uint32 addition; grouping preserves reference wrap for every byte, independent of padding values.",
            "Fql_phi_and_category3_tables": "Exact retained tokens; sequential semantics unchanged."})
    return patch


def assembly_gate(report, patch):
    asm = patch[OVERLAY + "asm/dot4_256.S"].decode()
    assert "#define DOT4 _pqf_tsuov256_dot4" in asm and "#define DOT4 pqf_tsuov256_dot4" in asm
    assert ".globl DOT4" in asm and ".type DOT4, %function" in asm
    assert ".size DOT4, .-DOT4" in asm and '.section .note.GNU-stack,"",%progbits' in asm
    body = asm.split("DOT4:\n", 1)[1].split("#if", 1)[0]
    pairs = [(0, 2), (1, 3), (0, 3), (1, 2)]
    expected = [f"movi v{i}.4s, #0" for i in range(16, 20)]
    expected += ["cmp x4, #16", "b.lo 2f", "1:"]
    expected += [f"ld1 {{v{i}.16b}}, [x{i}], #16" for i in range(4)]
    for high in (False, True):
        for i, (a, b) in enumerate(pairs):
            expected.append(f"umull{'2' if high else ''} v{i+4}.8h, v{a}.{16 if high else 8}b, v{b}.{16 if high else 8}b")
        expected += [f"uadalp v{i+16}.4s, v{i+4}.8h" for i in range(4)]
    expected += ["sub x4, x4, #16", "cmp x4, #16", "b.hs 1b", "2:"]
    expected += [f"addv s{i}, v{i}.4s" for i in range(16, 20)]
    expected += [f"fmov w{i+6}, s{i+16}" for i in range(4)]
    expected += ["cbz x4, 4f", "3:"]
    expected += [f"ldrb w{i+10}, [x{i}], #1" for i in range(4)]
    expected += [f"madd w{i+6}, w{a+10}, w{b+10}, w{i+6}" for i, (a, b) in enumerate(pairs)]
    expected += ["subs x4, x4, #1", "b.ne 3b", "4:",
                 "stp w6, w7, [x5]", "stp w8, w9, [x5, #8]", "ret"]
    assert tokens(body) == tokens("\n".join(expected)), "Exact leaf instruction/control-flow mismatch"
    stripped = re.sub(r"//[^\n]*", "", body)
    assert set(map(int, re.findall(r"\b[xw](\d+)\b", stripped))) <= set(range(14))
    assert set(map(int, re.findall(r"\b[vqds](\d+)\b", stripped))) <= set(range(8)) | set(range(16, 20))
    assert not re.search(r"\b(sp|bl|blr|x18|w18)\b", stripped)
    dis = (LANE / "disassembly.log").read_text()
    part = dis.split("_pqf_tsuov256_dot4:\n", 1)[1].split("\n_", 1)[0]
    rows = [re.fullmatch(r"([0-9a-f]{16})\s+(.+)", line) for line in part.splitlines() if line]
    assert all(rows)
    base = int(rows[0][1], 16)
    labels, instruction_index = {}, 0
    for line in expected:
        if line.endswith(":"):
            labels[line[:-1]] = base + 4 * instruction_index
        else:
            instruction_index += 1
    def norm(line):
        line = re.sub(r"0x[0-9a-fA-F]+", lambda m: str(int(m[0], 16)), line)
        return re.sub(r"\s+", "", line)
    transformed = []
    for line in expected:
        if line.endswith(":"):
            continue
        line = re.sub(r"\b([1234])[fb]\b", lambda m: str(labels[m[1]]), line)
        opcode, operands = line.split(" ", 1) if " " in line else (line, "")
        if opcode in ("movi", "ld1", "umull", "umull2", "uadalp", "addv"):
            width = re.search(r"\.(\d+[bhsd])", operands)[1]
            opcode += "." + width
            operands = re.sub(r"\.\d+[bhsd]", "", operands)
        transformed.append(norm(opcode + " " + operands))
    assert len(rows) == len(transformed)
    for i, (row, line) in enumerate(zip(rows, transformed)):
        assert int(row[1], 16) == base + 4 * i
        assert norm(row[2]) == line, ("disassembly", i, row[2], line)
    assert not re.search(r"\bbl\s+_pqf_tsuov128_dot4\b", dis)
    assert re.search(r"\bbl\s+_pqf_tsuov256_dot4\b", dis)
    symbols = {}
    for side in ("installed", "candidate"):
        symbols[side] = {line.split()[-1] for line in (LANE / f"exports-{side}.log").read_text().splitlines()}
    assert symbols["candidate"] - symbols["installed"] == {"_pqf_tsuov128_dot4", "_pqf_tsuov256_dot4"}
    assert not symbols["installed"] - symbols["candidate"]
    deps = [(LANE / f"dependencies-{side}.log").read_text().splitlines()[1:] for side in ("installed", "candidate")]
    assert deps[0] == deps[1]
    report["ABI_review"] = {
        "status": "PASS_STATIC", "instruction_count": len(rows),
        "actual_disassembly_sha256": sha(LANE / "disassembly.log"),
        "exact_source_instructions_and_branch_targets": True,
        "caller_saved_only": True, "no_stack_calls_or_frame_changes": True,
        "arguments": "x0..x3 four byte pointers, x4 size_t, x5 disjoint uint32[4] output",
        "vector_loop": "16 bytes each input only if remaining>=16; unsigned UMULL/UMULL2 plus widening UADALP",
        "tails": "0..15 scalar LDRB/MADD bytes; length0 dereferences no input; writes exactly16 output bytes",
        "aliasing": "Input planes may alias; C local sums array is disjoint from inputs.",
        "exports": "All reference exports retained; two assembly leaf symbols added.",
        "dependencies_equal": True, "dynamic_sentinel_probe": False}


class Binary:
    def __init__(self, data):
        self.data, self.cursor = data, 0

    def take(self, count):
        start = self.cursor
        self.cursor += count
        assert self.cursor <= len(self.data), ("truncated binary", start, count)
        return self.data[start:self.cursor]

    def integer(self, fmt):
        return struct.unpack(fmt, self.take(struct.calcsize(fmt)))[0]

    def field(self, count):
        assert self.integer("<Q") == count, ("field length", self.cursor, count)
        return self.take(count)

    def done(self):
        assert self.cursor == len(self.data), ("trailing bytes", self.cursor, len(self.data))


def fnv_fields(fields):
    value = 14695981039346656037
    for data in fields:
        for byte in struct.pack("<Q", len(data)) + data:
            value = ((value ^ byte) * 1099511628211) & ((1 << 64) - 1)
    return f"{value:016x}"


def full_records(report):
    a, b = [(LANE / f"full-{side}.bin").read_bytes() for side in ("installed", "candidate")]
    assert a == b
    parsed = Binary(a)
    checks, records = [], []
    for c in range(30):
        start = parsed.cursor
        seed, message = parsed.field(48), parsed.field(56)
        assert seed == bytes((j + (c >> ((j % 8) * 8))) & 255 for j in range(48))
        assert message == bytes(range(56))
        seeded = parsed.take(165)
        pk, sk = parsed.field(2170), parsed.field(64)
        after_keygen = parsed.take(165)
        sn, after_sign = parsed.field(2412), parsed.take(165)
        assert parsed.integer("<i") == -1
        after_verify = parsed.take(165)
        assert after_sign == after_verify, ("verify changed DRNG", c)
        assert seeded != after_keygen and after_keygen != after_sign
        next64 = parsed.field(64)
        changed_message = bytes([message[0] ^ 0x80]) + message[1:]
        check = fnv_fields([pk, changed_message, sn, b""])
        checks.append(check)
        records.append(dict(seed_index=c, byte_offset=start, byte_length=parsed.cursor-start,
            record_sha256=digest(a[start:parsed.cursor]), checksum=check,
            seed_sha256=digest(seed), pk_sha256=digest(pk), sk_sha256=digest(sk),
            signature_sha256=digest(sn), drng_sha256=list(map(digest,
                [seeded, after_keygen, after_sign, after_verify])), next64_sha256=digest(next64)))
    parsed.done()
    assert checks == (LANE / "full-output.log").read_text().splitlines()
    assert digest(a) == load(LANE / "full-output.json")["binary_sha256"]
    harness = (LANE / "full-output.c").read_text()
    for literal in ("record(f,&n,sizeof n);", "record(f,p,(size_t)n);",
        "message[0]^=0x80;", "assert(rejection==-1);",
        "h[j]=checksum(h[j],message,56);", "h[j]=checksum(h[j],NULL,0);"):
        assert literal in harness
    drng = (LANE / "candidate/project" / OVERLAY / "glue/TSUOV_256/drng.h").read_text()
    assert "#define SEEDLEN (55)" in drng
    assert len(re.findall(r"unsigned char \w+\[SEEDLEN\];", drng)) == 3
    report["full_output_review"] = {
        "status": "PASS", "records_per_side": 30, "formal_records_bound_per_side": 90,
        "scope": "30 unique untimed full-byte seed replays, each binds the same seed index in all3 formal batches; not90 independently captured full records.",
        "field_framing_bytes": 8, "endianness": "little (archived arm64 macOS)",
        "pk_sk_signature_lengths": [2170, 64, 2412], "drng_state_bytes": 165,
        "failed_verify": -1, "checksum_uses_post_rejection_message": True,
        "binary_sha256": {side: sha(LANE / f"full-{side}.bin") for side in ("installed", "candidate")},
        "records": records}
    return checks


def api_and_kat(report):
    data = [(LANE / f"api-{side}.bin").read_bytes() for side in ("installed", "candidate")]
    assert data[0] == data[1]
    p, failures, record_hashes = Binary(data[0]), 0, []
    for c in range(16):
        start = p.cursor
        p.field(2170)
        p.field(64)
        p.take(165 + 64)
        p.field(2412)
        signed_state = p.take(165)
        p.take(64)
        for mode in range(5):
            rc = p.integer("<i")
            expected = 0 if mode < 2 or (mode == 4 and c == 0) else -1
            assert rc == expected, ("API rejection", c, mode, rc)
            failures += rc == -1
            assert p.take(165) == signed_state, ("API verify DRNG", c, mode)
            p.take(64)
        record_hashes.append(digest(data[0][start:p.cursor]))
    p.done()
    assert failures == 47 and len(data[0]) == 100688
    for name, text in (("api-parity", "PASS 16"), ("oracle", "PASS 131460"),
                        ("oracle-sanitized", "PASS 131460"), ("full-output", None)):
        assert load(LANE / f"{name}.exit.json")["exit"] == 0
        if text:
            assert text in (LANE / f"{name}.log").read_text()
    paths = [LANE / f"kat-{side}/KAT_SIG_TSUOV_256.txt" for side in ("installed", "candidate")]
    kat = paths[0].read_bytes()
    assert kat == paths[1].read_bytes()
    expected = load(LANE / "kat-parity.json")
    assert digest(kat) == expected["sha256"] and len(kat) == expected["bytes"]
    entries, current = [], None
    for line in kat.decode().splitlines():
        if not line:
            continue
        key, value = line.split(" = ", 1)
        if key == "Count":
            if current is not None:
                entries.append(current)
            current = {}
        assert current is not None and key not in current
        current[key] = value
    if current is not None:
        entries.append(current)
    assert len(entries) == 100
    for i, entry in enumerate(entries):
        assert int(entry["Count"]) == i
        for name in ("Seed", "PK", "SK", "M", "Sn"):
            raw = bytes.fromhex(entry[name])
            assert len(raw) == int(entry[name + "_Len"]), ("KAT framing", i, name)
        assert int(entry["PK_Len"]) == 2170 and int(entry["SK_Len"]) == 64
        assert int(entry["Sn_Len"]) == 2412
    report.update(api_review={"status": "PASS_ARCHIVED_BYTES", "cases_per_side": 16,
        "actual_rejections_per_side": 47, "DRNG_state_bytes": 165,
        "record_sha256": record_hashes, "binary_sha256": digest(data[0]),
        "scope": "Parsed lengths/full bytes/verify statuses/DRNG parity; guards, immutable inputs, cross-verify and2/3 seed draws are archived harness checks, not independently rerun."},
        kat_records_per_side=100, kat_sha256=digest(kat), kat_bytes=len(kat),
        kat_scope="100 complete generated KAT records/side, every encoded field length checked; submitted official vectors not compared (NOKAT).",
        kat_directory_pattern="kat-{side}", kat_generation_exits={side: load(LANE / f"kat-{side}.exit.json")["exit"] for side in ("installed", "candidate")})
    assert set(report["kat_generation_exits"].values()) == {2}


def stats(values):
    ordered = sorted(values)
    position = .95 * (len(values) - 1)
    lo, hi = math.floor(position), math.ceil(position)
    return {"samples": len(values), "mean_us": statistics.mean(values) / 1000,
        "median_us": statistics.median(values) / 1000, "stdev_us": statistics.stdev(values) / 1000,
        "p95_us": (ordered[lo] + (ordered[hi] - ordered[lo]) * (position - lo)) / 1000,
        "min_us": min(values) / 1000, "max_us": max(values) / 1000}


def timing_gate(report, result, checks):
    operations = ("keygen", "sign", "verify")
    samples, hashes, bindings = {}, {}, []
    for side in ("installed", "candidate"):
        samples[side] = {"wall": [], "cpu": []}
        for batch in range(3):
            path = LANE / f"formal-{side}-{batch}.json"
            row = load(path)
            assert row["id"] == "sign-31" and row["instance"] == "TSUOV_256"
            assert row["complete"] is True and row["validation"] == "pass"
            assert row["sampling_policy"] == "fixed" and row["samples"] == 30
            assert row["worker_threads"] == 1 and row["message_bytes"] == 56
            assert row["message_bits"] == 448 and row["hash_repetitions"] == 1
            assert row["unit"] == "ns" and row["scope"] == "pqforge-reference-api"
            assert row["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert row["actual_backend"] == ("Reference_Implementation" if side == "installed" else "AArch64_Assembly")
            assert row["public_case_fnv1a64"] == checks
            assert load(path.with_suffix(".exit.json"))["exit"] == 0
            assert load(path.with_suffix(".command.json"))["argv"] == [
                str(LANE / "timing-runner"), "speed-cpu", report["libraries"][side]["path"],
                "30", str(path), "56"]
            for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
                assert len(row[key]) == 30
                for measurement in row[key]:
                    assert set(measurement) == set(operations)
                    assert all(type(v) in (int, float) and math.isfinite(v) and v > 0 for v in measurement.values())
                samples[side][clock].extend(row[key])
            hashes[str(path)] = sha(path)
            bindings.extend(dict(side=side, batch=batch, sample=i, replay_record=i, checksum=value)
                            for i, value in enumerate(checks))
    summary = {}
    archived = load(LANE / "timing-review.json")
    for clock in ("wall", "cpu"):
        summary[clock] = {}
        for side in samples:
            summary[clock][side] = {op: stats([
                sum(row[k] for k in operations) if op == "end_to_end" else row[op]
                for row in samples[side][clock]]) for op in (*operations, "end_to_end")}
            total = summary[clock][side]["end_to_end"]
            assert total["samples"] == result["timing"][clock][side]["samples"] == 90
            for metric in ("mean", "median"):
                ns = total[metric + "_us"] * 1000
                assert math.isclose(ns, result["timing"][clock][side][metric + "_ns"], abs_tol=1e-7)
                assert math.isclose(ns, archived["stats"][clock][side][metric + "_ns"], abs_tol=1e-7)
        summary[clock]["e2e_reduction_percent"] = {
            name: 100 * (1 - summary[clock]["candidate"]["end_to_end"][name + "_us"] /
                summary[clock]["installed"]["end_to_end"][name + "_us"]) for name in ("mean", "median")}
        for name, gain in summary[clock]["e2e_reduction_percent"].items():
            assert math.isclose(gain, result["reduction_percent"][clock][name], abs_tol=1e-11)
            assert math.isclose(gain, archived["reduction_percent"][clock][name], abs_tol=1e-11)
            assert gain >= 1 if clock == "wall" else gain > 0
    report.update(statistics=summary, raw_sha256=hashes, all_public_checksums_equal=True,
        actual_samples_per_side=90, formal_checksum_bindings=bindings,
        p95_method="linear interpolation at0.95*(n-1); sample standard deviation",
        timing_scope="Per-sample complete keygen+sign+verify sums, pooled3x30, no filtering or retiming; single thread without hard affinity.")


def main():
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    log_path = SUP / f"tsuov256-parent-review-{stamp}.log"
    report_path = SUP / "tsuov256-parent-review.json"
    if report_path.exists():
        previous = load(report_path)
        assert previous.get("failures") and previous.get("constraints", {}).get("native_executed") is False
        assert "parent_verification" not in previous, "Parent-updated report is protected"
        prior_log = Path(previous["diagnostics_log"])
        assert prior_log.parent == SUP and prior_log.name.startswith("tsuov256-parent-review-")
        archive = prior_log.with_suffix(".json")
        with archive.open("x") as f:
            json.dump(previous, f, indent=2)
            f.write("\n")
    report = dict(candidate_id="sign-31", parameter="TSUOV_256", decision="HOLD",
        parent_source_gate="HOLD", parent_evidence_gate="HOLD", parent_timing_gate="HOLD",
        parent_correctness_gate="PENDING_NATIVE_PARENT", diagnostics_log=str(log_path),
        constraints={"read_only_repo_and_lane": True, "native_executed": False,
            "retiming": False, "agents_spawned": False, "main_modified": False})
    failures = []
    with log_path.open("x") as log:
        def phase(name, callback):
            try:
                value = callback()
                log.write(f"PASS {name}\n")
                log.flush()
                print(f"PASS {name}", flush=True)
                return value
            except Exception:
                error = traceback.format_exc()
                failures.append(dict(phase=name, traceback=error))
                log.write(f"FAIL {name}\n{error}\n")
                log.flush()
                print(f"FAIL {name}: see {log_path}", flush=True)
                return None
        context = phase("binding/proof/source/tools/dependency bytes", lambda: manifests(report))
        if context is not None:
            baseline, result, source = context
            patch = phase("exact10-file patch/accepted snapshot/whole-core tokens/retained128", lambda: source_gate(report, baseline))
            if patch is not None:
                if phase("assembly/API/ABI and archived disassembly", lambda: (assembly_gate(report, patch), True)[1]):
                    report["parent_source_gate"] = "PASS"
            checks = phase("full30-seed bytes/framing/DRNG/failed-verify checksum", lambda: full_records(report))
            api_ok = phase("complete100KAT and direct16API binary records", lambda: (api_and_kat(report), True)[1])
            if checks is not None and api_ok:
                report["parent_evidence_gate"] = "PASS"
            if checks is not None:
                if phase("all180 raw samples/checksum binding/statistics independently recomputed",
                         lambda: (timing_gate(report, result, checks), True)[1]):
                    report["parent_timing_gate"] = "PASS"
            report["limitations"] = result["limitations"]
        report["failures"] = failures
        report["diagnostics_log_sha256"] = sha(log_path)
        if not failures and all(report[key] == "PASS" for key in
                ("parent_source_gate", "parent_evidence_gate", "parent_timing_gate")):
            report["decision"] = "PROMOTE"
        with report_path.open("w" if report_path.exists() else "x") as f:
            json.dump(report, f, indent=2)
            f.write("\n")
        print(json.dumps({key: report[key] for key in
            ("decision", "parent_source_gate", "parent_evidence_gate", "parent_timing_gate", "parent_correctness_gate")}))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
