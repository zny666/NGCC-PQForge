"""Read-only independent static review; no subprocess, ctypes or native execution.

Only the sibling parent-review JSON is generated. Existing lane artifacts,
including failed seal diagnostics, are never changed.
"""
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import re
import statistics
import struct
import tarfile
import time
import traceback

SUP = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/yuanyang1024-breadth-r08")
DEST = SUP / "yuanyang1024-parent-review.json"
PREFIX = "vendor/ngcc-opt-aarch64/kem-40/"
REF = "vendor/ngcc/kem-40/Implementations/Reference_Implementation/yuanyang-1024/"
OPS = ("keygen", "encaps", "decaps")
SIZES = {"pk": 1568, "sk": 3168, "ct": 1344, "ss": 32}
HASH_CACHE = {}
REPORT = {
    "candidate_id": "kem-40", "parameter": "yuanyang-1024",
    "decision": "HOLD", "parent_source_gate": "HOLD",
    "parent_evidence_gate": "HOLD", "parent_timing_gate": "HOLD",
    "parent_correctness_gate": "PENDING_NATIVE_PARENT",
    "review_mode": "independent-static-only",
    "execution_policy": "No native library loading, builds, timing, subprocesses, delegation or lane writes.",
    "checks": {}, "errors": [], "diagnostics": [],
}


def load(path):
    return json.loads(Path(path).read_text())


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha(path):
    p = Path(path)
    st = p.stat()
    key = (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns)
    if key not in HASH_CACHE:
        h = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(4 * 1024 * 1024), b""):
                h.update(chunk)
                if st.st_size > 16 * 1024 * 1024:
                    time.sleep(.002)
        assert key == (p.stat().st_dev, p.stat().st_ino, p.stat().st_size, p.stat().st_mtime_ns), p
        HASH_CACHE[key] = h.hexdigest()
    return HASH_CACHE[key]


def safe_relative(name):
    p = Path(name)
    assert not p.is_absolute() and ".." not in p.parts, name
    return p


def section(name, fn):
    print("checking", name, flush=True)
    try:
        details = fn()
        REPORT["checks"][name] = {"status": "PASS", **(details or {})}
        return True
    except Exception as exc:
        REPORT["checks"][name] = {"status": "HOLD"}
        REPORT["errors"].append({
            "section": name, "type": type(exc).__name__, "message": str(exc),
            "traceback": traceback.format_exc(),
        })
        print("HOLD", name, repr(exc), flush=True)
        return False


def binding_review():
    seal = load(LANE / "FINAL-BINDING.json")
    result = load(LANE / "result.json")
    baseline = load(LANE / "baseline.json")
    assert result["head"] == baseline["head"] == seal["head"]
    assert result["id"] == "kem-40" and result["parameter"] == seal["parameter"] == "yuanyang-1024"
    assert result["status"] == seal["status"] == "PROMOTE"
    assert result["sealed"] and result["parent_review_required"]
    for field, name in (
        ("source_manifest_sha256", "source-manifest.json"),
        ("proof_manifest_sha256", "proof-manifest.json"),
        ("result_sha256", "result.json"), ("patch_sha256", "promotion.patch"),
        ("frozen_archive_sha256", "frozen.tar"), ("runner_sha256", "timing-runner"),
    ):
        assert sha(LANE / name) == seal[field], name
    for name, count in (("source-manifest.json", "source_entries"),
                        ("proof-manifest.json", "proof_entries")):
        files = load(LANE / name)["files"]
        assert len(files) == seal[count]
        for rel, expected in files.items():
            assert sha(LANE / safe_relative(rel)) == expected, rel
        REPORT["source_count" if name.startswith("source") else "manifest_count"] = len(files)
    assert seal["libraries"] == result["timing"]["libraries"]
    for side, item in seal["libraries"].items():
        assert Path(item["path"]).is_absolute()
        assert Path(item["path"]).is_relative_to(LANE / side)
        assert sha(item["path"]) == item["sha256"], side
        assert sha(LANE / "raw/libraries" / side / Path(item["path"]).name) == item["sha256"]
    installed = seal["libraries"]["installed"]["sha256"]
    assert sha(LANE / "installed/build/modules/kem-40/lib/libyuanyang-1024.so") == installed
    receipt = load(LANE / "install-receipt.json")
    assert receipt["ordinary_builder_exact_equal"] and receipt["sha256"] == installed
    assert receipt["installed_path"] == seal["libraries"]["installed"]["path"]
    assert sha(LANE / "timing-runner") == load(LANE / "runner-freeze.json")["sha256"]
    REPORT.update(
        baseline_HEAD=baseline["head"], libraries=seal["libraries"],
        result_sha256=sha(LANE / "result.json"), final_binding_sha256=sha(LANE / "FINAL-BINDING.json"),
        frozen_archive_sha256=seal["frozen_archive_sha256"], limitations=result["limitations"],
        result_decision="PROMOTE", parent_native_status="not run in this static review",
    )
    return {"manifest_entries_verified": seal["source_entries"] + seal["proof_entries"],
            "original_FINAL_BINDING_verified": True, "installed_library_bytes_equal_builder": True}


def origins_review():
    base = LANE / "installed/project"
    origin = load(LANE / "source-origin.json")
    baseline = load(LANE / "baseline.json")
    references = baseline["reference_hashes"]
    selected = origin["selected_frozen_source_sha256"]
    expected = dict(references)
    for rel, digest in selected.items():
        if rel in expected:
            assert expected[rel] == digest
        expected[rel] = digest
    archive_hashes = {}
    csv_name = "benchmarks/ngcc-opt-aarch64/comparison.csv"
    csv_bytes = None
    with tarfile.open(LANE / "frozen.tar", "r|") as archive:
        for member in archive:
            if member.name not in expected and member.name != csv_name:
                continue
            assert member.isfile() and member.name not in archive_hashes, member.name
            with archive.extractfile(member) as f:
                content = f.read()
            archive_hashes[member.name] = sha_bytes(content)
            if member.name == csv_name:
                csv_bytes = content
        pax = dict(archive.pax_headers)
    for rel, digest in expected.items():
        assert archive_hashes[rel] == sha(base / rel) == digest, rel
        if rel in baseline["source_hashes"]:
            assert baseline["source_hashes"][rel] == digest, rel
        if rel in selected:
            assert sha(LANE / "source-snapshot/frozen" / rel) == digest, rel
        if not rel.startswith("vendor/ngcc-opt-aarch64/"):
            assert sha(LANE / "candidate/project" / rel) == digest, rel
    for rel, digest in references.items():
        assert sha(REPO / rel) == digest, rel
    assert csv_bytes is not None
    csv_sha = sha_bytes(csv_bytes)
    assert csv_sha == baseline["table_sha256"] == sha(SUP.parent / "breadth-r08/baseline.csv")
    assert csv_sha == sha(LANE / "source-snapshot/frozen" / csv_name)
    rows = list(csv.DictReader(io.StringIO(csv_bytes.decode())))
    assert len(rows) == 2070 == origin["baseline_csv_rows"] == load(LANE / "result.json")["baseline_csv_rows"]
    assert all(None not in row and None not in row.values() for row in rows)
    assert baseline["table_rows"] == 2054 == origin["supplied_baseline_table_rows_field"]
    command = load(LANE / "archive.command.json")
    assert command["argv"] == ["git", "-C", str(REPO), "archive", "--format=tar",
                               "--output=" + str(LANE / "frozen.tar"), baseline["head"]]
    assert load(LANE / "archive.exit.json")["exit"] == 0
    if "comment" in pax:
        assert pax["comment"] == baseline["head"]
    REPORT["baseline_csv"] = {
        "actual_frozen_data_rows": len(rows), "sha256": csv_sha,
        "supplied_table_rows": baseline["table_rows"], "field_error_preserved": True,
        "proof": "Streaming frozen tar member == installed project == sealed frozen snapshot == supplied CSV == baseline table_sha256.",
        "archive_pax_headers": pax, "selected_frozen_sources_verified": len(selected),
        "reference_hashes_verified_archive_and_repo": len(references),
    }
    REPORT["diagnostics"].append({
        "kind": "preexisting_seal_failure", "path": str(LANE / "seal.stderr"),
        "sha256": sha(LANE / "seal.stderr"), "exit": load(LANE / "seal.exit.json")["exit"],
        "text": (LANE / "seal.stderr").read_text(),
        "resolution": "Frozen CSV independently proves 2070 rows; stale supplied table_rows=2054 is preserved.",
    })
    assert load(LANE / "seal-r1.exit.json")["exit"] == 0
    assert load(LANE / "verify-seal.exit.json")["exit"] == 0
    return REPORT["baseline_csv"]


def dependencies_review():
    audit = load(LANE / "dependency-audit.json")
    origin = load(LANE / "source-origin.json")
    runner = load(LANE / "runner-provenance/build.json")
    for path, item in audit["closure"].items():
        assert sha(path) == sha(LANE / item["snapshot"]) == item["sha256"], path
    for path, item in origin["runner_dependency_snapshots"].items():
        assert sha(path) == sha(LANE / item["snapshot"]) == item["sha256"] == runner["dependencies"][path]
    assert set(origin["runner_dependency_snapshots"]) == set(runner["dependencies"])
    for name, tool in origin["tools"].items():
        assert str(Path(name).resolve(strict=True)) == tool["resolved_path"]
        assert sha(tool["resolved_path"]) == tool["sha256"], name
    for item in audit["tool_sdk_external_identities"].values():
        if isinstance(item, dict) and item.get("sha256"):
            assert sha(item["path"]) == item["sha256"]
            if "snapshot" in item:
                assert sha(LANE / item["snapshot"]) == item["sha256"]
    units = audit["compile_units"]
    counts = {}
    for unit in units:
        counts[unit["side"]] = counts.get(unit["side"], 0) + 1
        assert all(path in audit["closure"] for path in unit["dependencies"])
        cmd = load(LANE / unit["command_record"])
        stdout = LANE / unit["command_record"].replace(".command.json", ".stdout")
        assert load(LANE / unit["command_record"].replace(".command.json", ".exit.json"))["exit"] == 0
        import shlex
        deps = shlex.split(stdout.read_text().replace("\\\n", "").split(":", 1)[1])
        actual = []
        for dep in deps:
            p = Path(dep)
            actual.append(str((p if p.is_absolute() else Path(cmd["cwd"]) / p).resolve(strict=True)))
        assert actual == unit["dependencies"]
        source_cmd = shlex.split(unit["source_command"])
        pos = source_cmd.index("-o")
        del source_cmd[pos:pos + 2]
        source_cmd.remove("-c")
        source_cmd += ["-M", "-MT", "proof"]
        assert cmd["argv"] == source_cmd
    assert counts == {"candidate": 12, "installed": 10}
    assert runner["sha256"] == sha(LANE / "timing-runner")
    assert isinstance(runner["sources"], list) and runner["sources"]
    for unit in runner["sources"]:
        assert sha(unit["source"]) == unit["source_sha256"], unit["source"]
        object_snapshot = LANE / "source-snapshot/runner-provenance" / Path(unit["object"]).name
        assert sha(object_snapshot) == unit["object_sha256"], object_snapshot
        assert isinstance(unit["flags"], list) and unit["flags"]
    return {"compile_units": counts, "closure_entries": len(audit["closure"]),
            "runner_dependency_entries": len(runner["dependencies"]),
            "tools_verified": len(origin["tools"]),
            "runtime_limit": audit["tool_sdk_external_identities"]["runtime"]}


def apply_patch_in_memory():
    lines = (LANE / "promotion.patch").read_bytes().splitlines(keepends=True)
    outputs = {}
    index = 0
    base = LANE / "source-snapshot/frozen"
    while index < len(lines):
        header = lines[index].decode().rstrip("\n")
        match = re.fullmatch(r"diff --git a/(\S+) b/(\S+)", header)
        assert match and match[1] == match[2], header
        relative = str(safe_relative(match[1]))
        assert relative.startswith(PREFIX) and relative not in outputs
        index += 1
        if lines[index].startswith(b"new file mode "):
            assert lines[index] == b"new file mode 100644\n"
            index += 1
        old_name, new_name = lines[index:index + 2]
        assert new_name == ("+++ b/" + relative + "\n").encode()
        is_new = old_name == b"--- /dev/null\n"
        assert is_new or old_name == ("--- a/" + relative + "\n").encode()
        old = [] if is_new else (base / relative).read_bytes().splitlines(keepends=True)
        if is_new:
            assert not (base / relative).exists()
        result, cursor = [], 0
        index += 2
        hunks = 0
        while index < len(lines) and not lines[index].startswith(b"diff --git "):
            m = re.fullmatch(rb"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@[^\n]*\n", lines[index])
            assert m, lines[index]
            old_start, old_count, new_start, new_count = (
                int(m[1]), int(m[2] or b"1"), int(m[3]), int(m[4] or b"1"))
            start = old_start - 1 if old_count else old_start
            assert start >= cursor
            result.extend(old[cursor:start])
            cursor = start
            assert len(result) == (new_start - 1 if new_count else new_start)
            consumed = produced = 0
            index += 1
            while index < len(lines) and lines[index][:1] in (b" ", b"+", b"-"):
                line = lines[index]
                tag, body = line[:1], line[1:]
                if tag in (b" ", b"-"):
                    assert cursor < len(old) and old[cursor] == body, (relative, cursor)
                    cursor += 1
                    consumed += 1
                if tag in (b" ", b"+"):
                    result.append(body)
                    produced += 1
                index += 1
            assert (consumed, produced) == (old_count, new_count)
            hunks += 1
        assert hunks
        result.extend(old[cursor:])
        outputs[relative] = b"".join(result)
    return outputs


def tokens(text):
    text = re.sub(r"/\*.*?\*/|//[^\n]*", "", text, flags=re.S)
    return re.findall(r"\w+|[^\s]", text)


def source_review():
    outputs = apply_patch_in_memory()
    assert set(outputs) == {PREFIX + name for name in ("asm/forward1024.S", "glue/ntt1024.c", "implementation.json")}
    build = load(LANE / "candidate/build/kem-40.build.json")
    assert build["build_exit"] == 0 and build["parameters"] == ["yuanyang-1024"]
    assert build["modules"][0]["sha256"] == REPORT["libraries"]["candidate"]["sha256"]
    snapshot = Path(build["source_snapshot"])
    assert snapshot.is_relative_to(LANE / "candidate/build/sources")
    accepted = build["inputs_sha256"]
    assert set(accepted) == set(outputs) | {PREFIX + "asm/forward.S", PREFIX + "glue/ntt.c"}
    for rel, digest in accepted.items():
        short = rel[len(PREFIX):]
        assert sha(snapshot / rel) == sha(LANE / "candidate/project" / rel) == digest
        assert sha(LANE / "source-snapshot/candidate-overlay" / short) == digest
    for rel, content in outputs.items():
        assert sha_bytes(content) == accepted[rel] and content == (snapshot / rel).read_bytes()
    old_config = load(LANE / "source-snapshot/frozen" / PREFIX / "implementation.json")
    config = json.loads(outputs[PREFIX + "implementation.json"])
    expected = json.loads(json.dumps(old_config))
    expected["parameters"].append("yuanyang-1024")
    expected["assembly"].append("asm/forward1024.S")
    expected["overrides"]["yuanyang-1024"] = {
        "replace": {"src/yuanyang-1024/ntt.c": "glue/ntt1024.c"},
        "include_dirs": [], "add": [], "defines": []}
    assert config == expected and config["required_features"] == []
    for name in ("glue/ntt.c", "asm/forward.S"):
        assert sha(LANE / "source-snapshot/frozen" / PREFIX / name) == accepted[PREFIX + name]
        assert sha(LANE / "installed/project" / PREFIX / name) == accepted[PREFIX + name]
    ref = (LANE / "source-snapshot/frozen" / REF / "ntt.c").read_text()
    candidate = outputs[PREFIX + "glue/ntt1024.c"].decode()
    extern = "extern void yy1024_forward4(uint32_t *, uint32_t *, unsigned long, uint32_t);"
    assert candidate.count(extern) == 1
    reduced = candidate.replace(extern, "")
    dispatch = re.compile(
        r"if \(ht >= 4\) \{\s*\\\n\s*yy1024_forward4\(a \+ j1, a \+ j2, ht, s\);\s*\\\n"
        r"\s*\} else \{\s*\\\n(?P<body>.*?for \(unsigned j = j1; j < j2; j\+\+\).*?\}\s*\\\n)"
        r"\s*\}\s*\\\n", re.S)
    reduced, count = dispatch.subn(lambda m: m["body"], reduced)
    assert count == 1 and tokens(reduced) == tokens(ref)
    for side in ("installed", "candidate"):
        project = LANE / side / "project"
        for p in (LANE / "source-snapshot/frozen" / REF).iterdir():
            if p.is_file():
                rel = REF + p.name
                assert sha(project / rel) == sha(p)
                work = LANE / side / "work/kem-40/src/yuanyang-1024" / p.name
                if work.exists():
                    assert sha(work) == sha(p), work
    normalized = {}
    for field in ("compile_flags", "cxxflags", "assembly_flags"):
        normalized[field] = build[field].replace(str(LANE / "candidate/project"), "<PROJECT>")
        assert "-O2" in normalized[field] and "-O3" not in normalized[field]
        assert "SYSTEM_RANDOMNESS" not in normalized[field] and "-DNDEBUG" not in normalized[field]
    installed = load(LANE / "installed/build/build.json")
    for field in ("cflags", "cxxflags"):
        assert "-O2" in installed[field] and "-O3" not in installed[field]
        assert "SYSTEM_RANDOMNESS" not in installed[field] and "-DNDEBUG" not in installed[field]
    REPORT.update(
        accepted_build_path=str(LANE / "candidate/build/kem-40.build.json"),
        accepted_overlay_sha256=accepted,
        patch_outputs_sha256={r: sha_bytes(c) for r, c in outputs.items()},
        normalized_flags=normalized,
        source_review="Exact in-memory unified patch bytes match accepted snapshot. All reference NTT tokens retained except one extern and ht>=4 dispatch; ht1/2 scalar, inverse, alias paths and remaining source retained. Existing 512 bytes/config preserved.",
    )
    return {"patch_changed_files": 3, "accepted_overlay_files": len(accepted),
            "source_snapshot": str(snapshot), "ntt_reference_tokens_equal_after_dispatch_removal": True,
            "preserved_512_config_exact": True, "ordinary_O2_receipts_verified": True,
            "flags_note": "Reference lacks ISA flag; candidate adds armv8.4 crypto/sha3. Other effective C options and include sets are checked below."}


def mach_text(path):
    data = Path(path).read_bytes()
    magic, _, _, _, ncmds, _, _, _ = struct.unpack_from("<8I", data)
    assert magic == 0xFEEDFACF
    offset = 32
    for _ in range(ncmds):
        cmd, size = struct.unpack_from("<II", data, offset)
        if cmd == 0x19:
            count = struct.unpack_from("<I", data, offset + 64)[0]
            for j in range(count):
                section_offset = offset + 72 + 80 * j
                name = data[section_offset:section_offset + 16].split(b"\0")[0]
                segment = data[section_offset + 16:section_offset + 32].split(b"\0")[0]
                if name == b"__text" and segment == b"__TEXT":
                    addr, length, file_offset = struct.unpack_from("<QQI", data, section_offset + 32)
                    return addr, data[file_offset:file_offset + length]
        offset += size
    raise AssertionError("Mach-O __text missing")


def arithmetic_review():
    q, radix, psi = 2147352577, 1 << 32, 1606082042
    assert q < 1 << 31 and ((q - 2) * q + 1) % radix == 0
    bound = (q - 1) ** 2 + (radix - 1) * q
    assert bound < 1 << 64 and bound // radix < 2 * q
    assert pow(psi, 1024, q) == q - 1 and pow(psi, 2048, q) == 1
    table = (LANE / "source-snapshot/frozen" / REF / "ntttable.h").read_text()
    for name, root in (("qntt_GMb", psi), ("qntt_iGMb", pow(psi, -1, q))):
        stored = list(map(int, re.findall(r"(\d+)u", re.search(name + r"\[YUANYANG_D\] = \{(.*?)\};", table, re.S)[1])))
        expected = [0] + [pow(root, int(f"{i:010b}"[::-1], 2), q) * radix % q for i in range(1, 1024)]
        assert stored == expected, name
    assert int(re.search(r"QNTT_INV_N_MONTY\s+(\d+)u", table)[1]) == pow(1024, -1, q) * radix % q
    asm = (LANE / "source-snapshot/candidate-overlay/asm/forward1024.S").read_text()
    asm_clean = re.sub(r"/\*.*?\*/|//[^\n]*", "", asm, flags=re.S)
    assert not re.search(r"\b(?:[xw](?:18|19|2\d|30)|sp|bl|blr|[vqds](?:8|9|1[0-5]))\b", asm_clean)
    expected_asm = [
        "mov w4, #1", "movk w4, #0x7ffe, lsl #16", "dup v16.4s, w4",
        "sub w4, w4, #2", "dup v17.4s, w4", "dup v2.4s, w3",
        "ldr q0, [x0]", "ldr q1, [x1]", "umull v4.2d, v1.2s, v2.2s",
        "umull2 v5.2d, v1.4s, v2.4s", "mul v6.4s, v1.4s, v2.4s",
        "mul v6.4s, v6.4s, v17.4s", "umlal v4.2d, v6.2s, v16.2s",
        "umlal2 v5.2d, v6.4s, v16.4s", "uzp2 v1.4s, v4.4s, v5.4s",
        "sub v1.4s, v1.4s, v16.4s", "sshr v6.4s, v1.4s, #31",
        "and v6.16b, v6.16b, v16.16b", "add v1.4s, v1.4s, v6.4s",
        "add v4.4s, v0.4s, v1.4s", "sub v4.4s, v4.4s, v16.4s",
        "sshr v6.4s, v4.4s, #31", "and v6.16b, v6.16b, v16.16b",
        "add v4.4s, v4.4s, v6.4s", "sub v5.4s, v0.4s, v1.4s",
        "sshr v6.4s, v5.4s, #31", "and v6.16b, v6.16b, v16.16b",
        "add v5.4s, v5.4s, v6.4s", "str q4, [x0], #16",
        "str q5, [x1], #16", "subs x2, x2, #4", "b.ne 1b", "ret",
    ]
    actual = [line.strip() for line in asm_clean.splitlines()
              if line.strip() and not line.lstrip().startswith(("#", ".")) and not line.strip().endswith(":")]
    assert actual == expected_asm
    dis = (LANE / "disassembly-candidate.stdout").read_text()
    leaf = dis.split("_yy1024_forward4:\n", 1)[1].split("_yuanyang_center_lift_q:", 1)[0]
    insns = [re.split(r"\s+", line.strip(), maxsplit=1)[1] for line in leaf.splitlines() if line.strip()]
    assert len(insns) == len(expected_asm) == 33
    assert not re.search(r"\b(?:[xw](?:18|19|2\d|30)|sp|bl|blr|[vqds](?:8|9|1[0-5]))\b", leaf)
    assert insns[-1] == "ret" and "umull.2d" in insns[8] and "umull2.2d" in insns[9]
    assert "uzp2.4s" in insns[14] and "#0x1f" in insns[16]
    lib_addr, lib_text = mach_text(REPORT["libraries"]["candidate"]["path"])
    leaf_start = int(leaf.split()[0], 16)
    lib_bytes = lib_text[leaf_start - lib_addr:leaf_start - lib_addr + 4 * len(insns)]
    objects = list((LANE / "raw/objects/candidate").glob("*forward1024.S.o"))
    assert len(objects) == 1
    _, object_text = mach_text(objects[0])
    assert object_text == lib_bytes and len(object_text) == 132
    # Execute only a bounded integer model, not native code or full transforms.
    checks = 0
    edge = (0, 1, 2, q // 2, q // 2 + 1, q - 2, q - 1)
    for a in edge:
        for b in edge:
            for root in edge:
                z = b * root
                m = (z * (q - 2)) & (radix - 1)
                total = z + m * q
                assert total % radix == 0 and total <= bound
                high = total >> 32
                d = (high - q) & (radix - 1)
                v = (d + (q if d >> 31 else 0)) & (radix - 1)
                assert v == b * root * pow(radix, -1, q) % q
                plus = (a + v - q) & (radix - 1)
                plus = (plus + (q if plus >> 31 else 0)) & (radix - 1)
                minus = (a - v) & (radix - 1)
                minus = (minus + (q if minus >> 31 else 0)) & (radix - 1)
                assert (plus, minus) == ((a + v) % q, (a - v) % q)
                checks += 1
    stage_calls = tails = 0
    for logn in range(1, 11):
        n = 1 << logn
        for level in range(logn):
            m, ht = 1 << level, n // (2 << level)
            for i in range(m):
                j1, j2 = 2 * i * ht, (2 * i + 1) * ht
                assert 0 <= j1 < j2 and j2 + ht <= n and m + i < 1024
                if ht >= 4:
                    assert ht % 4 == 0 and j1 + ht <= j2
                    stage_calls += 1
                else:
                    assert ht in (1, 2)
                    tails += 1
    REPORT["assembly_review"] = {
        "bounded_integer_cases": checks, "roots_verified": 2048,
        "wide_call_ranges_checked": stage_calls, "scalar_tail_ranges_checked": tails,
        "leaf_instructions": 33, "leaf_bytes_sha256": sha_bytes(lib_bytes),
        "object_text_equals_candidate_leaf_bytes": True,
        "range_bound_u64": bound,
        "proof": "For canonical inputs, m=-b*s*q^-1 mod 2^32 cancels lowword; sum has no uint64 overflow and highword<2q. high-q in [-q,q) lies in signed32; SSHR/AND correction equals reference unsigned mask. Add/sub remain canonical since q<2^31. UZP2 selects highword lanes 0,1,2,3. Disjoint halves, 16-byte loads/stores, positive count multiple4, unchanged scalar ht1/2.",
        "abi": "Only x0-x4 and v0-v6/v16-v17 written; x30 only implicit RET read. No x18, callee-saved GPR/SIMD, SP, calls or stack accesses. NZCV is caller-clobbered. Static only; dynamic ABI sentinel pending.",
    }
    return REPORT["assembly_review"]


def canonical(text):
    return "".join(line.rstrip("\r \t") + "\n" for line in text.split("\n") if line.rstrip("\r \t")).encode()


def kat_review():
    paths = [LANE / f"kat-{side}/KAT_KEM_YuanYang-KEM.txt" for side in ("installed", "candidate")]
    assert paths[0].read_bytes() == paths[1].read_bytes()
    result = load(LANE / "result.json")["kat"]
    assert sha(paths[0]) == result["sha256"]
    parsed = []
    for side, path in zip(("installed", "candidate"), paths):
        assert sha(path) == sha(LANE / "raw" / f"kat-{side}" / path.name)
        rows = []
        for block in path.read_text().strip().split("\n\n"):
            items = [line.split(" = ", 1) for line in block.splitlines()]
            row = dict(items)
            assert len(items) == len(row) == 11 and int(row["Count"]) == len(rows)
            for name in ("Seed", "PK", "SK", "CT", "SS"):
                data = bytes.fromhex(row[name])
                assert len(data) == int(row[name + "_Len"])
                assert len(data) == (64 if name == "Seed" else SIZES[name.lower()])
            rows.append(row)
        assert len(rows) == 100
        parsed.append(rows)
        assert load(LANE / f"kat-{side}.exit.json")["exit"] in (0, 2)
    assert parsed[0] == parsed[1]
    text = paths[0].read_text()
    assert sha_bytes(canonical(text)) == result["canonical_sha256"]
    official = [line.split() for line in (LANE / "source-snapshot/frozen/vendor/ngcc/kem-40/kat.sha256").read_text().splitlines()
                if "yuanyang-1024/KAT_KEM_yuanyang-1024.txt" in line]
    assert len(official) == 1 and official[0][1] == "strict"
    assert sha_bytes(canonical(text.split("Count = 10\n")[0])) == official[0][0] == result["official_expected_sha256"]
    assert result["official_matched_records"] == [10]
    REPORT.update(
        kat_records_per_side=100, kat_sha256=sha(paths[0]), official_matched_records=10,
        kat_canonical_sha256=sha_bytes(canonical(text)),
        kat_scope="100 complete generated full-byte KAT records per side, 500 sized byte fields each. Only first10 match frozen official strict manifest; no 100-official-vector claim.",
    )
    return {"records_per_side": 100, "validated_byte_fields_per_side": 500,
            "complete_file_exact_equal": True, "official_matched_records": 10,
            "sha256": REPORT["kat_sha256"]}


def sm3(data):
    return hashlib.new("sm3", data).digest()


def drng_seed(seed):
    def df(data):
        return b"".join(sm3(bytes([i]) + (440).to_bytes(4, "big") + data)
                        for i in (1, 2))[:55]
    v = df(seed)
    return v + df(b"\0" + v) + (1).to_bytes(55, "big")


def drng_generate(state, size):
    assert len(state) == 165 and 0 < size <= 1024
    v, c, counter = [int.from_bytes(state[i:i + 55], "big") for i in (0, 55, 110)]
    modulus = 1 << 440
    output = b"".join(sm3(((v + i) % modulus).to_bytes(55, "big")) for i in range((size + 31) // 32))[:size]
    h = int.from_bytes(sm3(b"\3" + state[:55]), "big")
    new = ((v + h + c + counter) % modulus).to_bytes(55, "big") + state[55:110] + ((counter + 1) % modulus).to_bytes(55, "big")
    return output, new


def check_rng(record):
    state = bytes.fromhex(record["state"])
    next64, after = drng_generate(state, 64)
    assert next64.hex() == record["next64"] and after.hex() == record["state_after_next64"]
    return state


def keygen_sampling(seed, sk, expected_state):
    state = drng_seed(seed)
    parity_rejections = 0
    sampled = []
    # One whole 1024-byte ring sampler consumes one DRNG refill.
    for attempt in range(255):
        stream, state = drng_generate(state, 1024)
        f = bytes(((1 - 2 * (v & 1)) * sum(t <= (v >> 1) for t in (32, 85, 114, 125, 128))) & 255 for v in stream)
        sampled.append(sha_bytes(f))
        if sum(v & 1 for v in f) % 2 == 0:
            parity_rejections += 1
            continue
        gstream, state = drng_generate(state, 1024)
        if f != sk[:1024]:
            raise AssertionError("Earlier odd-parity pair requires independent polynomial invertibility evidence; static gate cannot infer rejection")
        kp_stream, state = drng_generate(state, 1024)
        assert sk[1568:1600] == kp_stream[:32]
        assert state == expected_state
        assert sk[1536:1568] == sm3(sk[1600:] + b"\2\0")
        return {"attempts": attempt + 1, "parity_rejections": parity_rejections,
                "invertibility_rejections": 0, "sampled_f_sha256": sampled,
                "accepted_g_stream_sha256": sha_bytes(gstream)}
    raise AssertionError("No accepted sampler within255 attempts")


def complete_records_review():
    assert sm3(b"abc").hex() == "66c7f0f462eeedd9d1f2d46bdc10e4e24167c4875cf2f7a2297da02b8f4ba8e0"
    all_records, hashes, rejections = {}, {}, {}
    for side in ("installed", "candidate"):
        path = LANE / f"complete-runner-records-{side}.json"
        doc = load(path)
        assert doc["physical_parameter"] == "yuanyang-1024" and doc["reference_metadata_instance"] == "YuanYang-KEM"
        assert doc["library_sha256"] == REPORT["libraries"][side]["sha256"]
        assert sha(path) == sha(LANE / "raw" / path.name)
        hashes[side] = sha(path)
        assert len(doc["records"]) == 30
        checksums = []
        side_rejects = []
        for sample, r in enumerate(doc["records"]):
            assert r["sample"] == sample
            seed = bytes((j + (sample >> (8 * (j % 8)))) & 255 for j in range(48))
            assert r["seed"] == seed.hex() and r["message"] == bytes(range(56)).hex()
            kg, enc, dec = (r[k] for k in OPS)
            assert kg["status"] == enc["status"] == dec["status"] == 0
            for node, keys in ((kg, ("pk", "sk")), (enc, ("ct", "ss")), (dec, ("ss",))):
                for key in keys:
                    assert len(bytes.fromhex(node[key])) == node[key + "_len"] == SIZES[key]
            assert kg["sk"][1600 * 2:] == kg["pk"]
            states = [check_rng(node["drng"]) for node in (kg, enc, dec)]
            assert states[1] == states[2] and enc["ss"] == dec["ss"]
            _, after_enc = drng_generate(states[0], 32)
            assert after_enc == states[1]
            side_rejects.append(keygen_sampling(seed, bytes.fromhex(kg["sk"]), states[0]))
            value = 14695981039346656037
            for data in (bytes.fromhex(kg["pk"]), bytes(range(56)), b"", bytes.fromhex(enc["ct"])):
                for byte in len(data).to_bytes(8, "little") + data:
                    value = ((value ^ byte) * 1099511628211) & ((1 << 64) - 1)
            checksum = f"{value:016x}"
            assert checksum == r["public_fnv1a64"]
            checksums.append(checksum)
        for batch in range(3):
            assert load(LANE / f"formal-{side}-{batch}.json")["public_case_fnv1a64"] == checksums
        all_records[side] = doc["records"]
        rejections[side] = side_rejects
    assert all_records["installed"] == all_records["candidate"]
    assert rejections["installed"] == rejections["candidate"]
    parity = load(LANE / "complete-runner-parity.json")
    assert parity["files"] == hashes
    REPORT["complete_record_review"] = {
        "records_per_side": 30, "reconstructed_checksums_per_side": 90,
        "full_pk_sk_ct_ss_lengths_status_drng_exact_equal": True,
        "records_sha256": hashes, "seed_schedule": "original-48-byte-sample-index-v1",
        "independent_drng": "SM3_df seed, 1024-byte sampling refills, post-keygen state,32-byte encaps refill,next64 and resulting165-byte state independently reconstructed. No native scheme invocation.",
        "keygen_rejections_per_sample": rejections["installed"],
        "parity_rejections_per_side": sum(r["parity_rejections"] for r in rejections["installed"]),
        "invertibility_rejections_per_side": 0,
        "scope": "Accepted f and Kprime sampled exactly; parity-rejected attempts reconstructed. Algebraic correctness of accepted public key/inverse remains native-parent work.",
    }
    return REPORT["complete_record_review"]


def direct_api_review():
    api = load(LANE / "direct-api.json")
    assert api["status"] == "PASS" and api["sizes"] == SIZES
    assert api["libraries"] == [REPORT["libraries"][side] for side in ("installed", "candidate")]
    rows = {r["case"]: r for r in api["records"]}
    assert len(rows) == len(api["records"]) == 510
    counts = {"paired_exact_checks": 0, "cross_decapsulations": 0, "length_failures": 0,
              "independently_checked_implicit_rejections": 0}
    for offset in (0, 1, 3, 7, 15):
        for case in range(6):
            prefix = f"offset{offset}/seed{case}/"
            def observed(name):
                row = rows[prefix + name]
                values = []
                for full, descriptor in zip(row["complete"], row["observed"]):
                    if isinstance(descriptor, dict):
                        data = bytes.fromhex(full)
                        assert len(data) == descriptor["bytes"] and sha_bytes(data) == descriptor["sha256"]
                        values.append(data)
                    else:
                        assert full == descriptor
                        values.append(full)
                assert len(values) == len(row["complete"]) == len(row["observed"])
                rng = values[-1]
                assert len(rng) == 394
                stream, state = drng_generate(rng[:165], 64)
                assert stream == rng[165:229] and state == rng[229:]
                if name.startswith("cross"):
                    counts["cross_decapsulations"] += 1
                else:
                    assert row["exact_equal"] is True
                    counts["paired_exact_checks"] += 1
                return values
            kg, enc, dec = (observed(k) for k in OPS)
            assert kg[:3] == [0, 1568, 3168] and enc[:3] == [0, 32, 1344]
            pk, sk, secret, ct = kg[3], kg[4], enc[3], enc[4]
            assert len(pk) == 1568 and len(sk) == 3168 and len(ct) == 1344 and len(secret) == 32
            assert sk[1600:] == pk and sk[1536:1568] == sm3(pk + b"\2\0")
            seed = bytes((17 * case + i) & 255 for i in range(48))
            keygen_sampling(seed, sk, kg[-1][:165])
            es = bytes((29 * case + 3 * i + 1) & 255 for i in range(48))
            ds = bytes((31 * case + 7 * i + 2) & 255 for i in range(48))
            _, enc_state = drng_generate(drng_seed(es), 32)
            assert enc[-1][:165] == enc_state
            assert dec == [0, 32, secret, dec[-1]] and dec[-1][:165] == drng_seed(ds)
            for consumer in (0, 1):
                assert observed(f"cross{consumer}") == dec
            for position in (0, len(ct) // 2, len(ct) - 1):
                bad = bytearray(ct)
                bad[position] ^= 128
                rejected = observed(f"corrupt{position}")
                assert rejected[:2] == [0, 32] and rejected[2] != secret
                # First half of pseudohash512 is SM3(message || 02 00).
                expected = sm3(sk[1568:1600] + bytes(bad) + b"\x2b\x02\x00")
                assert rejected[2] == expected and rejected[-1] == dec[-1]
                counts["independently_checked_implicit_rejections"] += 1
            for claim in (0, len(pk) - 1, len(pk) + 1):
                claimed = observed(f"pkclaim{claim}")
                assert claimed[:3] == [0, 32, 1344] and len(claimed[3]) == 32 and len(claimed[4]) == 1344
                assert claimed[-1] == enc[-1]
            for field, size in (("sk", len(sk)), ("ct", len(ct))):
                for claim in (0, size - 1, size + 1):
                    failure = observed(f"{field}claim{claim}")
                    assert failure == [-1, 0x12345678, b"\xA5" * 32, dec[-1]]
                    counts["length_failures"] += 1
    assert counts == {"paired_exact_checks": 450, "cross_decapsulations": 60,
                      "length_failures": 180, "independently_checked_implicit_rejections": 90}
    for key, value in counts.items():
        assert api[key] == load(LANE / "result.json")["direct_api_counts"][key] == value
    assert load(LANE / "direct-api.exit.json")["exit"] == 0
    REPORT["direct_api_review"] = {
        **counts, "record_rows": 510, "sha256": sha(LANE / "direct-api.json"),
        "byte_descriptors_verified_against_complete_values": True,
        "implicit_secret_oracle": "Independent hashlib SM3(Kprime||corrupt_ct||43||02||00); no installed pseudohash call.",
        "evidence_limit": "450 paired checks store only one complete tuple plus exact_equal flag. Two-sided execution equality and guards/input immutability are frozen harness assertions with successful exit, not independently recorded second tuples. Parent fullAPI/ABI runtime validation is pending.",
        "drng_scope": "All510 recorded state+next64+state_after independently rebuilt; failure and decaps state equal seeded state; all encaps records consume exactly one32-byte generate.",
        "offsets": [0, 1, 3, 7, 15],
    }
    return REPORT["direct_api_review"]


def stats(values):
    ordered = sorted(values)
    position = .95 * (len(values) - 1)
    lower, upper = math.floor(position), math.ceil(position)
    return {
        "samples": len(values), "mean_us": statistics.mean(values) / 1000,
        "median_us": statistics.median(values) / 1000,
        "p95_us": (ordered[lower] + (ordered[upper] - ordered[lower]) * (position - lower)) / 1000,
        "stdev_us": statistics.stdev(values) / 1000,
        "min_us": min(values) / 1000, "max_us": max(values) / 1000,
    }


def compare_numbers(actual, expected):
    assert set(actual) == set(expected)
    for key, value in actual.items():
        if isinstance(value, dict):
            compare_numbers(value, expected[key])
        else:
            assert math.isclose(value, expected[key], rel_tol=0, abs_tol=1e-11), (key, value, expected[key])


def timing_review():
    summary, raw_hashes, batches = {}, {}, {}
    result = load(LANE / "result.json")
    samples = {side: {"wall": [], "cpu": []} for side in ("installed", "candidate")}
    for side in samples:
        library = REPORT["libraries"][side]
        for batch in range(3):
            path = LANE / f"formal-{side}-{batch}.json"
            data = load(path)
            assert data["id"] == "kem-40" and data["instance"] == "YuanYang-KEM"
            assert data["validation"] == "pass" and data["complete"] is True
            assert data["samples"] == 30 and data["unit"] == "ns" and data["worker_threads"] == 1
            assert data["message_bytes"] == 56 and data["message_bits"] == 448 and data["hash_repetitions"] == 1
            assert data["actual_backend"] == ("Reference_Implementation" if side == "installed" else "AArch64_Assembly")
            assert data["scope"] == "pqforge-reference-api"
            assert data["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert len(data["public_case_fnv1a64"]) == 30
            for name, clock in (("measurements", "wall"), ("cpu_measurements", "cpu")):
                assert len(data[name]) == 30
                for sample in data[name]:
                    assert set(sample) == set(OPS)
                    assert all(type(v) in (int, float) and math.isfinite(v) and v > 0 for v in sample.values())
                samples[side][clock].extend(data[name])
            assert sha(path) == sha(LANE / "raw" / path.name) == result["timing"]["raw_sha256"][path.name]
            assert load(LANE / f"formal-{side}-{batch}.exit.json")["exit"] == 0
            cmd = load(LANE / f"formal-{side}-{batch}.command.json")
            assert cmd["argv"][1:] == ["speed-cpu", library["path"], "30", str(path), "56"]
            assert cmd["jobs"] == 1 and cmd["math_threads"] == 1
            raw_hashes[str(path)] = sha(path)
            batches[side, batch] = data
    for key, data in batches.items():
        assert data["public_case_fnv1a64"] == batches["installed", 0]["public_case_fnv1a64"]
    with (LANE / "raw/stage-times.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 540
    for row in rows:
        assert row["physical_parameter"] == "yuanyang-1024"
        data = batches[row["side"], int(row["batch"])]
        index, operation = int(row["sample"]), row["operation"]
        assert float(row["wall_ns"]) == data["measurements"][index][operation]
        assert float(row["cpu_ns"]) == data["cpu_measurements"][index][operation]
    assert len({(r["side"], r["batch"], r["sample"], r["operation"]) for r in rows}) == 540
    for clock in ("wall", "cpu"):
        summary[clock] = {}
        for side in samples:
            summary[clock][side] = {
                op: stats([sum(row[k] for k in OPS) if op == "end_to_end" else row[op]
                           for row in samples[side][clock]]) for op in (*OPS, "end_to_end")}
        summary[clock]["e2e_reduction_percent"] = {
            field: 100 * (1 - summary[clock]["candidate"]["end_to_end"][field + "_us"]
                          / summary[clock]["installed"]["end_to_end"][field + "_us"])
            for field in ("mean", "median")}
    compare_numbers(summary, result["timing"]["statistics"])
    compare_numbers(summary, load(LANE / "timing-review.json")["statistics"])
    compare_numbers(summary["wall"]["e2e_reduction_percent"], result["wall_e2e_reduction_percent"])
    compare_numbers(summary["cpu"]["e2e_reduction_percent"], result["cpu_e2e_reduction_percent"])
    assert all(v >= 1 for v in summary["wall"]["e2e_reduction_percent"].values())
    assert all(v > 0 for v in summary["cpu"]["e2e_reduction_percent"].values())
    REPORT.update(
        statistics=summary, raw_sha256=raw_hashes, all_public_checksums_equal=True,
        actual_samples_per_side=90, scope="Complete keygen+encaps+decaps API per sample.",
        p95_method="Linear interpolation at0.95*(n-1); sample standard deviation.",
    )
    return {"raw_batches_per_side": 3, "samples_per_side": 90,
            "wall_stage_values": 540, "cpu_stage_values": 540,
            "raw_CSV_exact_equal_JSON": True, "result_statistics_exact_within_1e-11": True}


def reference_limits_review():
    base = LANE / "source-snapshot/frozen" / REF
    ntt = (base / "ntt.c").read_text()
    residue = ntt.split("qntt_inverse_residue(", 1)[1].split("#undef QNTT_RESIDUE_INVERSE_STAGE", 1)[0]
    assert re.findall(r"QNTT_RESIDUE_INVERSE_STAGE\(1u << (\d+)\)", residue) == [str(i) for i in range(8, 0, -1)]
    assert "This file was generated for yuanyang-512:" in ntt
    kem = (base / "kem.c").read_text()
    assert "pseudohash(512,pk,pk_len_bytes*8" in kem
    assert "if(ct_len_bytes!=yy_get_ciphertext_bytes() || sk_len_bytes!=yy_get_sk_len_bytes())" in kem
    kg = (base / "kem-keygen.c").read_text()
    assert "#define YUANYANG_KEYGEN_MAX_ATTEMPTS  255u" in kg
    assert "if (eval_at_one_is_even_mod2(decoded.f))" in kg
    assert "if (!public_key_from_pair(decoded.h, decoded.f, g))" in kg
    assert load(LANE / "oracle-run.exit.json")["exit"] == 0
    oracle = load(LANE / "oracle-run.stdout")
    assert oracle == load(LANE / "result.json")["oracle"]
    REPORT["reference_helper_limits"] = [
        "qntt_inverse_residue starts HM=256 instead of HM=512 for1024 and omits that required stage. It is preserved; no mathematical1024 inverse claim for this helper.",
        "ntt.c comment still describes d512/bitrev9/psi898500465; actual1024 tables independently verify bitrev10/psi1606082042.",
        "Reference encapsulation decodes a full public key but hashes claimed pk length without validating it; pkclaim0/1567/1569 parity preserves this behavior and does not claim hardened bounds.",
        "Keygen255-attempt cap, even-parity rejection and public_key_from_pair invertibility failure path retained exactly. Formal seeds have independently reconstructed parity rejections, no observed invertibility rejection.",
        "Native oracle counters are sealed evidence only, not rerun here. Assembly uninstrumented; ordinary API libraries not sanitizer builds. Parent rebuild/fullAPI/integer/dynamic ABI work is separate.",
    ]
    return {"helper_limit_confirmed_from_actual_frozen_tokens": True,
            "oracle_record_sha256": sha(LANE / "oracle-run.stdout"), "oracle_sealed_counts": oracle}


def flags_review():
    import shlex
    audit = load(LANE / "dependency-audit.json")
    units = {"installed": {}, "candidate": {}}
    for item in audit["compile_units"]:
        args = shlex.split(item["source_command"])
        pos = args.index("-c")
        prefix = args[1:pos]
        # Both sides share all ordinary C options; candidate has one ISA addition.
        normalized = []
        for arg in prefix:
            arg = arg.replace(str(LANE / (item["side"] + "/project")), "<PROJECT>")
            if arg.startswith("-march="):
                assert arg == "-march=armv8.4-a+crypto+sha3"
                continue
            normalized.append(arg)
        source = Path(args[-1]).name
        if source == "link_shim.c":
            variant = "Reference_Implementation" if item["side"] == "installed" else "AArch64_Assembly"
            metadata = [arg for arg in normalized if arg.startswith(("-DNGCC_VARIANT=", "-DNGCC_FLAGS="))]
            assert len(metadata) == 2
            assert next(arg for arg in metadata if arg.startswith("-DNGCC_VARIANT=")) == '-DNGCC_VARIANT="' + variant + '"'
            flags_text = next(arg for arg in metadata if arg.startswith("-DNGCC_FLAGS=")).split("=", 1)[1]
            assert flags_text.startswith('"') and flags_text.endswith('"')
            effective = shlex.split(flags_text[1:-1])
            effective = [arg.replace(str(LANE / (item["side"] + "/project")), "<PROJECT>") for arg in effective]
            if item["side"] == "candidate":
                assert effective.count("-march=armv8.4-a+crypto+sha3") == 1
                effective.remove("-march=armv8.4-a+crypto+sha3")
            assert all(arg in normalized for arg in effective)
            normalized = [arg for arg in normalized if arg not in metadata]
        if source.endswith(".S"):
            continue
        if source == "ntt1024.c":
            source = "ntt.c"
        assert source not in units[item["side"]]
        units[item["side"]][source] = sorted(normalized)
    assert units["installed"] == units["candidate"]
    return {"paired_C_translation_units": len(units["installed"]),
            "effective_options_equal_except_candidate_ISA": True,
            "normalization": "Sorted actual compiler option tokens; replace side project roots; validate shim backend and flags metadata separately; remove verified candidate march flag.",
            "per_source_normalized_options": units["installed"]}


def main():
    seal_before = sha(LANE / "FINAL-BINDING.json")
    binding = section("binding", binding_review)
    origins = section("frozen_origins_and_baseline", origins_review)
    deps = section("tools_and_dependencies", dependencies_review)
    source = section("patch_and_source", source_review)
    arithmetic = section("assembly_integer_ABI_tail", arithmetic_review)
    kat = section("full_KAT", kat_review)
    complete = section("formal_full_records_DRNG_rejections", complete_records_review)
    api = section("full_API_failure_implicit_reject", direct_api_review)
    timing = section("independent_raw_timing", timing_review)
    limits = section("reference_limits_and_existing_oracle", reference_limits_review)
    flags = section("effective_reference_candidate_flags", flags_review)
    stable = section("seal_stability", lambda: (
        {"same_FINAL_BINDING_bytes": True}
        if sha(LANE / "FINAL-BINDING.json") == seal_before
        else (_ for _ in ()).throw(AssertionError("FINAL-BINDING changed during review"))))
    REPORT["parent_source_gate"] = "PASS" if binding and origins and deps and source and arithmetic and limits and flags and stable else "HOLD"
    REPORT["parent_evidence_gate"] = "PASS" if binding and origins and deps and kat and complete and api and limits and stable else "HOLD"
    REPORT["parent_timing_gate"] = "PASS" if binding and timing and complete and stable else "HOLD"
    if all(REPORT[k] == "PASS" for k in ("parent_source_gate", "parent_evidence_gate", "parent_timing_gate")):
        REPORT["decision"] = "PROMOTE"
    REPORT["decision_scope"] = "Static promotion recommendation only; publication blocked until parent_correctness_gate=PASS from separate ordinaryO2 rebuild and independent fullAPI/integer/ABI."
    REPORT["review_script_sha256"] = sha(Path(__file__))
    REPORT["read_only_inputs"] = {"repo": str(REPO), "lane": str(LANE)}
    REPORT["generated_files"] = [str(Path(__file__)), str(DEST)]
    DEST.write_text(json.dumps(REPORT, indent=2) + "\n")
    print(json.dumps({k: REPORT[k] for k in ("decision", "parent_source_gate",
          "parent_evidence_gate", "parent_timing_gate", "parent_correctness_gate")}), flush=True)
    print("errors", len(REPORT["errors"]), flush=True)


if __name__ == "__main__":
    main()
