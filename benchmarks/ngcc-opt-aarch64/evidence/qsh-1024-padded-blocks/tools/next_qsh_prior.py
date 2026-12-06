"""Preserve legacy single-call CPU quantization, without changing any samples."""
from next_pair import H, save, sha
import json
import math
from pathlib import Path


def legacy_check(raw, p, reference):
    assert (raw["id"], raw["instance"]) == ("hash-24", p)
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
            assert row["hash"] > 0 if clock == "wall" else row["hash"] > 0


from next_hash_tail_prior_archive import collect
