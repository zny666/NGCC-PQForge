"""Collect sealed FORS timing evidence matching an installed CEDRUSC-512s."""
import csv
import json
import statistics
from next_pair import R, sha


def collect(old, installed_root=R):
    prior = R / "benchmarks/ngcc-opt-aarch64/evidence/cedrusc-fors-prefix512s"
    summary = json.loads((prior / "statistics.json").read_text())
    accepted = summary["candidate"]["wall_ns"]["end_to_end"]
    assert all(abs(float(old[k+"_us"])-accepted[k+"_us"]) < 1.1e-6
               for k in ("mean", "median"))
    seal = json.loads((prior / "correctness/evidence-seal.json").read_text())
    samples = json.loads((prior / "raw-samples.json").read_text())
    source_hashes = json.loads((prior / "repository-source-hashes.json").read_text())
    prefixes = ("vendor/ngcc-opt-aarch64/sign-03/private/512s/",
                "vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-512s/",
                "vendor/ngcc-opt-aarch64/sign-03/asm/",
                "vendor/ngcc-opt-aarch64/_shared/sm3/")
    bound_sources = {p: digest for p, digest in source_hashes.items()
                     if p.startswith(prefixes)}
    assert "vendor/ngcc-opt-aarch64/sign-03/private/512s/cedrusc_batch.c" in bound_sources
    assert len(bound_sources) >= 4
    for rel, digest in bound_sources.items():
        assert sha(installed_root / rel) == digest, rel
    files, recomputed = {}, {}
    for side in ("installed", "candidate"):
        assert len(samples[side]) == 90
        wall, cpu = [], []
        for batch in range(3):
            path = prior / "raw" / f"{side}-{batch}.json"
            digest = sha(path)
            assert seal[f"CEDRUSC-512s/{side}-{batch}.json"] == digest
            raw = json.loads(path.read_text())
            assert raw["id"] == "sign-03" and raw["instance"] == "CEDRUSC-512s"
            assert raw["validation"] == "pass" and raw["complete"]
            assert raw["samples"] == 30 and raw["unit"] == "ns"
            assert raw["worker_threads"] == 1 and raw["actual_backend"] == "AArch64_Assembly"
            records = [r for r in samples[side] if r["batch"] == batch]
            assert [r["sample"] for r in records] == list(range(30))
            assert len(raw["measurements"]) == len(raw["cpu_measurements"]) == len(raw["public_case_fnv1a64"]) == 30
            for index, record in enumerate(records):
                assert record["raw_sha256"] == digest
                assert record["wall_ns"] == raw["measurements"][index]
                assert record["cpu_ns"] == raw["cpu_measurements"][index]
                assert record["public_case_fnv1a64"] == raw["public_case_fnv1a64"][index]
                assert set(record["wall_ns"]) == set(record["cpu_ns"]) == {"keygen", "sign", "verify"}
                wall.append(sum(record["wall_ns"].values()) / 1000)
                cpu.append(sum(record["cpu_ns"].values()) / 1000)
            files["previous/raw/fors-prefix-" + path.name] = path.read_bytes()
        recomputed[side] = {
            "wall": {"mean_us": statistics.mean(wall), "median_us": statistics.median(wall)},
            "cpu": {"mean_us": statistics.mean(cpu), "median_us": statistics.median(cpu)}}
        for clock, stored in (("wall", "wall_ns"), ("cpu", "cpu_ns")):
            assert all(abs(recomputed[side][clock][k+"_us"] -
                           summary[side][stored]["end_to_end"][k+"_us"]) < 1.1e-6
                       for k in ("mean", "median"))
    assert [r["public_case_fnv1a64"] for r in samples["installed"]] == [
        r["public_case_fnv1a64"] for r in samples["candidate"]]
    for filename in ("statistics.json", "decision.json", "raw-samples.json",
                     "repository-source-hashes.json", "source-mapping.json", "build.json",
                     "correctness/evidence-seal.json", "correctness/timing-ready-seal.json",
                     "correctness/semantic-acceptance.json", "correctness/semantic-binding.json"):
        files["previous/fors-prefix/" + filename] = (prior / filename).read_bytes()
    files["previous/measurement-record.json"] = (json.dumps(dict(
        source=str(prior), original_seal_sha256=sha(prior / "correctness/evidence-seal.json"),
        samples_per_side=90, raw_files=6, all_public_fingerprints_paired=True,
        original_raw_sha256_verified=True, recomputed_statistics=recomputed,
        selected_installed_sources_sha256=bound_sources), indent=2) + "\n").encode()
    return files


if __name__ == "__main__":
    rows = list(csv.DictReader((R / "benchmarks/ngcc-opt-aarch64/comparison.csv").open()))
    old = next(r for r in rows if r["candidate_id"] == "sign-03" and
               r["parameter"] == "CEDRUSC-512s" and r["operation"] == "end_to_end")
    files = collect(old)
    print("CEDRUS512S PRIOR SEALED RAW PASS", len(files), flush=True)
