"""Preserve legacy single-call CPU quantization, without changing any samples."""
from next_pair import H, save, sha
import json
import math
from pathlib import Path


def legacy_check(raw, p, reference):
    assert (raw["id"], raw["instance"]) == ("hash-23", p)
    assert raw["actual_backend"] == ("Reference_Implementation" if reference else "AArch64_Assembly")
    assert raw["complete"] is True and raw["validation"] == "pass"
    assert raw["samples"] == 30 and raw["worker_threads"] == 1 and raw["unit"] == "ns"
    assert raw["hash_repetitions"] == 1 and raw["message_bytes"] == 56
    assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
    assert raw["cpu_timer"] == "CLOCK_PROCESS_CPUTIME_ID" and raw["cpu_timer_resolution_ns"] == 1000
    assert len(raw["public_case_fnv1a64"]) == 30
    for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
        assert len(raw[key]) == 30
        for row in raw[key]:
            assert set(row) == {"hash"} and math.isfinite(row["hash"])
            assert row["hash"] > 0 if clock == "wall" else row["hash"] >= 0


def collect(lane, identity, p, rows):
    assert identity == "hash-23"
    original = H/"next_hash_tail_prior_archive.py"
    source = original.read_text()
    old = 'assert set(sample) == {"hash"} and math.isfinite(sample["hash"]) and sample["hash"] > 0'
    assert source.count(old) == 1
    new = 'assert set(sample) == {"hash"} and math.isfinite(sample["hash"]) and (sample["hash"] > 0 if clock == "wall" else sample["hash"] >= 0)'
    source = source.replace(old, new)
    adapted = lane/"qilin-prior-quantized.py"
    if adapted.exists():
        assert adapted.read_text() == source
    else:
        adapted.write_text(source)
        save(lane/"prior-preservation-failure.json", dict(
            original_helper_sha256=sha(original), failure="Legacy optimized CPU samples contain exact zero.",
            historical_repetitions=1, historical_cpu_resolution_ns=1000,
            sample_values_unchanged=True, current_formal_repetitions=256))
    namespace = {"__name__":"qilin_prior_quantized", "__file__":str(adapted)}
    exec(compile(source, str(adapted), "exec"), namespace)
    namespace["collect"](lane, identity, p, rows)
    dest = lane/p/"prior-preserved"
    record = json.loads((dest/"prior-record.json").read_text())
    zeros = []
    for name, value in record["raw_sha256"].items():
        path = Path(name)
        assert sha(path) == value
        raw = json.loads(path.read_text())
        legacy_check(raw, p, raw["actual_backend"] == "Reference_Implementation")
        indices = [i for i, row in enumerate(raw["cpu_measurements"]) if row["hash"] == 0]
        if indices:
            zeros.append(dict(raw_sha256=value, sample_indices=indices))
    record["legacy_cpu_quantization"] = dict(repetitions=1, resolution_ns=1000,
        zero_samples=zeros, sample_values_unchanged=True, adaptation_helper_sha256=sha(__file__))
    save(dest/"prior-record.json", record)
    manifest = json.loads((dest/"manifest.json").read_text())
    manifest["prior-record.json"] = sha(dest/"prior-record.json")
    save(dest/"manifest.json", manifest)
