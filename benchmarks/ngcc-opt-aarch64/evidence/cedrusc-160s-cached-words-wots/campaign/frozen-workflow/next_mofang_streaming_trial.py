"""Isolated MoFang tail-only padding trial; never publishes source or tables."""
import csv
import ctypes as CT
import importlib.util
import json
import math
from pathlib import Path
import random
import re
import shutil
import statistics
import sys

from next_pair import H, R, C, PY, budget, run, save, sha
from next_guarded_region import EndRegion
from next_mofang_model import digest

PARAMETERS = ("MoFang-256", "MoFang-512", "MoFang-768", "MoFang-1024",
              "MoFang-256-XOF", "MoFang-768-XOF")
LANE = C / "mofang-streaming-r78"
BASELINE = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules")
REFERENCE = R / "vendor/ngcc/hash-19/MoFang/Implementations/Reference_Implementation"
RUNNER_LANE = C / "mofang256-breadth-r19"


def transform(text):
    start = text.index("    uint64_t padded_input_len_bits =")
    marker = re.search(r"\n    uint64_t (?:state|in_g)\[3\]\[3\]", text[start:])
    assert marker is not None
    stop = start + marker.start()
    original = text[start:stop]
    assert original.count("malloc(") == 1 and original.count("memcpy(") == 1
    replacement = """    /* Absorb full input blocks directly. Retain the padded final key
       throughout squeezing, including when output overlaps the input. */
    const uint64_t full_blocks = input_len_bits / 1152;
    const unsigned tail_bits = (unsigned)(input_len_bits % 1152);
    const unsigned tail_bytes = tail_bits / 8;
    const unsigned remaining_bits = tail_bits % 8;
    unsigned char tail[144] = {0};
    if (tail_bytes != 0)
        memcpy(tail, input + full_blocks * 144, tail_bytes);
    tail[tail_bytes] = (unsigned char)(0x80U >> remaining_bits);
    if (remaining_bits != 0)
        tail[tail_bytes] |= (unsigned char)(
            input[full_blocks * 144 + tail_bytes] &
            (0xFFU << (8 - remaining_bits)));
"""
    text = text[:start] + replacement + text[stop:]
    old = "    uint64_t blocks = padded_input_len_bits / 1152;"
    assert text.count(old) == 1
    text = text.replace(old, "    const uint64_t blocks = full_blocks + 1;")
    old = "    for (uint64_t t = 0; t < blocks; t++) {"
    assert text.count(old) == 1
    text = text.replace(old, old + """
        const unsigned char *block = t == full_blocks ? tail : input + t * 144;""")
    assert text.count("padded_input + t * 144") == 1
    text = text.replace("padded_input + t * 144", "block")
    text = text.replace("padded_input[t*144 + ", "block[")
    assert text.count("    free(padded_input);") == 1
    text = text.replace("    free(padded_input);\n", "")
    assert "padded_input" not in text and "malloc(" not in text
    # All compression and output code outside the padding/load changes is kept.
    return text


def setup():
    import fcntl
    with (H.parent / "main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        LANE.mkdir()
        for side in ("current", "candidate"):
            root = LANE / side / "project"
            root.mkdir(parents=True)
            for folder in ("tools", "metadata"):
                shutil.copytree(R / folder, root / folder,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            (root / "benchmarks/data/aarch64").mkdir(parents=True)
            shutil.copy2(R / "benchmarks/data/aarch64/performance.json",
                         root / "benchmarks/data/aarch64/performance.json")
            (root / "vendor").mkdir()
            (root / "vendor/ngcc").symlink_to(R / "vendor/ngcc", target_is_directory=True)
            base = root / "vendor/ngcc-opt-aarch64/hash-19"
            base.parent.mkdir()
            shutil.copytree(R / "vendor/ngcc-opt-aarch64/hash-19", base)
        for parameter in PARAMETERS:
            current = LANE / "current/project/vendor/ngcc-opt-aarch64/hash-19" / (parameter + ".c")
            candidate = LANE / "candidate/project/vendor/ngcc-opt-aarch64/hash-19" / (parameter + ".c")
            candidate.write_text(transform(current.read_text()))
        with (R / "benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as stream:
            rows = [r for r in csv.DictReader(stream) if r["candidate_id"] == "hash-19"
                    and r["parameter"] in PARAMETERS]
        assert len(rows) == 12
        save(LANE / "previous-table-rows.json", rows)
        freeze = json.loads((RUNNER_LANE / "runner-freeze.json").read_text())
        assert sha(RUNNER_LANE / "timing-runner") == freeze["sha256"]
        assert sha(freeze["core"]) == freeze["core_sha256"]
        shutil.copy2(RUNNER_LANE / "timing-runner", LANE / "timing-runner")
        save(LANE / "runner-freeze.json", freeze)
        save(LANE / "frozen-inputs.json", {
            "status": "STAGED", "source_changes": "Padding and block loads only.",
            "sources": {str(p.relative_to(LANE)): sha(p)
                for side in ("current", "candidate")
                for p in (LANE / side / "project").rglob("*")
                if p.is_file() and not p.is_symlink()},
            "baseline_libraries": {p: sha(BASELINE / "hash-19/lib" / ("lib" + p + ".so"))
                for p in PARAMETERS},
            "coordinator_sha256": sha(__file__),
            "guard_helper_sha256": sha(H / "next_guarded_region.py"),
            "integer_model_sha256": sha(H / "next_mofang_model.py"),
            "publication_pending": True,
            "limitations": "Valid bounded input storage; no allocation-failure compatibility claim."
        })
        shutil.copy2(__file__, LANE / Path(__file__).name)
    print("MOFANG STREAMING STAGED", flush=True)


def frozen():
    record = json.loads((LANE / "frozen-inputs.json").read_text())
    assert record["coordinator_sha256"] == sha(__file__)
    assert record["guard_helper_sha256"] == sha(H / "next_guarded_region.py")
    assert record["integer_model_sha256"] == sha(H / "next_mofang_model.py")
    for relative, value in record["sources"].items():
        assert sha(LANE / relative) == value, relative
    for parameter, value in record["baseline_libraries"].items():
        assert sha(BASELINE / "hash-19/lib" / ("lib" + parameter + ".so")) == value
    return record


def module(parameter, side):
    return (BASELINE / "hash-19/lib" / ("lib" + parameter + ".so") if side == "reference"
            else LANE / side / parameter / "build/modules/hash-19/lib" / ("lib" + parameter + ".so"))


def build(parameter, side):
    assert parameter in PARAMETERS and side in ("current", "candidate", "parent")
    root = LANE / ("candidate" if side == "parent" else side) / "project"
    sys.path.insert(0, str(root / "tools"))
    spec = importlib.util.spec_from_file_location("mofang_streaming_arm", root / "tools/arm_optimization.py")
    arm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arm)
    import subprocess
    arm.subprocess.check_output = lambda argv, **kw: budget.run(
        argv, check=True, stdout=subprocess.PIPE, **kw).stdout
    work = LANE / side / parameter
    arm.build("hash-19", [parameter], work / "work", work / "build", jobs=1)
    print("MOFANG STREAMING BUILD PASS", parameter, side, flush=True)


def api(parameter, side="candidate"):
    functions = []
    for label in ("reference", "current", side):
        library = CT.CDLL(str(module(parameter, label)))
        function = library.CryptHash
        function.argtypes = [CT.c_int, CT.c_void_p, CT.c_ulonglong, CT.c_void_p]
        function.restype = CT.c_int
        functions.append((label, library, function))
    width = int(parameter.split("-")[1])
    xof = "XOF" in parameter
    outputs = sorted({0, 1, 7, 8, width-1, width, width+1, 2048}) if xof else [width]
    lengths = sorted(set(range(17)) | {c+d for c in (1152, 2304, 3456, 4608, 32768)
        for d in (-9, -8, -7, -1, 0, 1, 7, 8, 9)} | {448, 65536})
    rng = random.Random(0x1978)
    checks, overlaps, integer_checks = [], 0, 0
    with budget.slot():
        for case, bits in enumerate(lengths):
            data = bytes(rng.getrandbits(8) for _ in range((bits+7)//8))
            for requested in outputs:
                size = (requested+7)//8
                results = []
                # An inaccessible page immediately follows the exact input/output;
                # empty input points at that page and must never be read.
                for label, library, function in functions:
                    source, output = EndRegion(data), EndRegion(b"\xa5"*size)
                    try:
                        rc = function(requested, source.pointer, bits, output.pointer)
                        results.append((rc, output.bytes()))
                        assert source.bytes() == data
                    finally:
                        source.close()
                        output.close()
                assert results[0] == results[1] == results[2], (parameter, bits, requested)
                assert results[0][0] == 0
                expected = results[0][1]
                if parameter in ("MoFang-256", "MoFang-512", "MoFang-256-XOF") and case < 24:
                    assert expected == digest(data, bits, parameter, requested)
                    integer_checks += 1
                for delta in (-7, 0, 7):
                    message_start = 32 + max(0, -delta)
                    output_start = message_start + delta
                    end = max(message_start + len(data), output_start + size)
                    for label, library, function in functions:
                        buffer = (CT.c_ubyte*(end+32))(*([0xa5]*(end+32)))
                        address = CT.addressof(buffer)
                        CT.memmove(address+message_start, data, len(data))
                        wanted = bytearray(bytes(buffer))
                        wanted[output_start:output_start+size] = expected
                        rc = function(requested, address+message_start, bits, address+output_start)
                        assert rc == 0 and bytes(buffer) == bytes(wanted), (label, bits, delta)
                        overlaps += 1
                checks.append({"bits": bits, "requested": requested,
                    "output_sha256": __import__("hashlib").sha256(expected).hexdigest()})
        # Full 165-byte RNG context must stay unchanged, as for the hash runner.
        for label, library, function in functions:
            seedfn = library.ngcc_seed
            seedfn.argtypes = [CT.c_void_p, CT.c_size_t]
            seedfn.restype = CT.c_int
            seed = (CT.c_ubyte*48)(*range(48))
            assert seedfn(seed, 48) == 0
            ctx = (CT.c_ubyte*165).in_dll(library, "drng_algorithm")
            before = bytes(ctx)
            source, output = EndRegion(bytes(range(56))), EndRegion(b"\xa5"*(width//8))
            try:
                assert function(width, source.pointer, 448, output.pointer) == 0
                assert bytes(ctx) == before and bytes(seed) == bytes(range(48))
            finally:
                source.close()
                output.close()
    save(LANE / parameter / ("api-" + side + ".json"), {
        "status": "PASS", "parameter": parameter, "checks": checks,
        "integer_checks": integer_checks, "overlap_checks": overlaps,
        "libraries": {label: sha(module(parameter, label)) for label, _, _ in functions},
        "scope": "Exact output, bit padding, XOF masking, end-page bounds, input immutability, overlapping output and DRNG165.",
        "publication_pending": True})
    print("MOFANG STREAMING API PASS", parameter, side, len(checks), overlaps, flush=True)


def timing(parameter):
    work = LANE / parameter
    assert json.loads((work / "api-candidate.json").read_text())["status"] == "PASS"
    assert sha(LANE / "timing-runner") == json.loads((LANE / "runner-freeze.json").read_text())["sha256"]
    raw, arrays = {}, {clock: {side: [] for side in ("reference", "current", "candidate")}
                      for clock in ("wall", "cpu")}
    fingerprints = None
    for batch, order in enumerate((("reference", "current", "candidate"),
                                  ("candidate", "reference", "current"),
                                  ("current", "candidate", "reference"))):
        for side in order:
            tag = f"formal-{side}-{batch}"
            run(work, tag, [LANE / "timing-runner", "speed-cpu", module(parameter, side),
                           "30", work / (tag+".json"), "56", "256"])
            record = json.loads((work / (tag+".json")).read_text())
            assert record["samples"] == 30 and record["hash_repetitions"] == 256
            keys = record["public_case_fnv1a64"]
            if fingerprints is None:
                fingerprints = keys
            assert keys == fingerprints
            for clock, key, elapsed in (("wall", "measurements", "hash_batch_elapsed_ns"),
                                        ("cpu", "cpu_measurements", "hash_batch_cpu_elapsed_ns")):
                samples = record[key]
                assert len(samples) == 30 and len(record[elapsed]) == 30
                for sample, total in zip(samples, record[elapsed]):
                    assert sample["hash"] == total / 256 and math.isfinite(total) and total > 0
                arrays[clock][side].extend(s["hash"] for s in samples)
            raw[tag] = sha(work / (tag+".json"))
    results, accept = {}, True
    for clock, sides in arrays.items():
        stats = {side: {"mean_ns": statistics.mean(values),
                        "median_ns": statistics.median(values)} for side, values in sides.items()}
        reductions = {base: {metric: 100*(1-stats["candidate"][metric]/stats[base][metric])
                             for metric in ("mean_ns", "median_ns")}
                      for base in ("reference", "current")}
        accept &= all(value >= 1 if clock == "wall" else value > 0
                      for row in reductions.values() for value in row.values())
        results[clock] = {"statistics": stats, "reductions_percent": reductions}
    save(work / "timing-review.json", {"status": "PASS", "decision": "PROMOTE" if accept else "HOLD",
        "statistics": results, "raw_sha256": raw, "samples_per_side": 90,
        "same_batch": True, "publication_pending": True,
        "remaining_release_gates": "Independent parent rebuild, compiler provenance, original raw preservation and actual-main verification."})
    print("MOFANG STREAMING TIMING", parameter, "PROMOTE" if accept else "HOLD", flush=True)


def main():
    action = sys.argv[1]
    if action == "setup":
        setup()
        return
    frozen()
    if action == "cohort":
        for parameter in PARAMETERS:
            work = LANE / parameter
            work.mkdir()
            build(parameter, "current")
            build(parameter, "candidate")
            api(parameter)
            timing(parameter)
            decision = json.loads((work / "timing-review.json").read_text())["decision"]
            if decision == "PROMOTE":
                build(parameter, "parent")
                api(parameter, "parent")
        frozen()
        save(LANE / "cohort-completed.json", {"status": "PASS", "parameters": list(PARAMETERS),
             "decisions": {p: json.loads((LANE/p/"timing-review.json").read_text())["decision"]
                           for p in PARAMETERS}, "publication_pending": True})
        print("MOFANG STREAMING COHORT FINISHED", flush=True)
    else:
        raise ValueError(action)


if __name__ == "__main__":
    main()
