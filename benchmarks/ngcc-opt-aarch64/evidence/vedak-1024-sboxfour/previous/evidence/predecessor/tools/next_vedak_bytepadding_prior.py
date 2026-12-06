"""Validate and preserve the complete initial Vedak publications."""
from next_pair import R, save, sha
from next_hash_direct_report_evidence import raw_check, summary, numeric_equal
from pathlib import Path
import json
import shutil


def check(root, parameter, rows, current_build=None):
    root = Path(root)
    load = lambda rel: json.loads((root/rel).read_text())
    manifest = load("manifest.json")
    assert set(manifest) == {str(f.relative_to(root)) for f in root.rglob("*")
                             if f.is_file() and f != root/"manifest.json"}
    for rel, value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(root/rel) == value, rel
    pub = load("publication.json")
    assert (pub["candidate_id"], pub["parameter"]) == ("hash-27", parameter)
    assert pub.get("decision", "PROMOTE") == "PROMOTE"
    arrays = {s:{c:[] for c in ("wall", "cpu")} for s in ("installed", "candidate")}
    hashes, fingerprints = {}, []
    for side in arrays:
        for batch in range(3):
            rel = f"raw/formal-{side}-{batch}.json"
            raw = load(rel)
            raw_check(raw, "hash-27", parameter, side == "installed")
            assert raw["hash_repetitions"] == 256
            hashes[rel] = sha(root/rel)
            fingerprints.append(raw["public_case_fnv1a64"])
            for clock, key, elapsed in (("wall", "measurements", "hash_batch_elapsed_ns"),
                                       ("cpu", "cpu_measurements", "hash_batch_cpu_elapsed_ns")):
                assert len(raw[elapsed]) == 30
                assert all(row["hash"] == total/256 for row, total in zip(raw[key], raw[elapsed]))
                arrays[side][clock].extend(row["hash"] for row in raw[key])
    assert all(fp == fingerprints[0] for fp in fingerprints)
    stats = {clock:{side:{op:summary(arrays[side][clock]) for op in ("hash", "end_to_end")}
                    for side in arrays} for clock in ("wall", "cpu")}
    for clock in stats:
        for side in arrays:
            numeric_equal(stats[clock][side], pub["statistics"][clock][side])
    assert len(rows) == 2 and {r["operation"] for r in rows} == {"hash", "end_to_end"}
    for row in rows:
        assert (row["candidate_id"], row["parameter"]) == ("hash-27", parameter)
        for key, value in stats["wall"]["candidate"][row["operation"]].items():
            assert abs(float(row[key])-value) <= 1.1e-6
    width = parameter.split("-")[-1]
    asm = {"512":"sbox.S", "768":"sbox768.S", "1024":"sbox1024.S"}[width]
    inputs = pub["parent_source_inputs_sha256"]
    relevant = [f"vendor/ngcc-opt-aarch64/hash-27/glue/{parameter}/CryptHash_AlgorithmInstance.c",
                f"vendor/ngcc-opt-aarch64/hash-27/asm/{asm}"]
    # Later publications add other parameter implementations to the shared overlay.
    # Bind the measured implementation and its assembly independently of that metadata.
    adopted = {rel:inputs[rel] for rel in relevant}
    for rel, value in adopted.items():
        preserved = [root/p for p in manifest if p.endswith("/"+rel) and sha(root/p) == value]
        assert preserved, rel
        if current_build is not None:
            assert current_build["inputs_sha256"][rel] == value
    return dict(status="PASS", prior_table_rows=rows, raw_sha256=hashes,
                predecessor_manifest_sha256=sha(root/"manifest.json"),
                prior_statistics=stats, fingerprints=fingerprints[0],
                adopted_inputs_sha256=adopted, repetitions=256)


def collect(lane, identity, parameter, rows):
    assert identity == "hash-27"
    lane = Path(lane)
    selected = [r for r in rows if (r["candidate_id"], r["parameter"]) == (identity, parameter)]
    origin = R/"benchmarks/ngcc-opt-aarch64/evidence"/parameter.lower()
    current = json.loads((lane/"current"/parameter/"build/hash-27.build.json").read_text())
    record = check(origin, parameter, selected, current)
    dest = lane/parameter/"prior-preserved"
    dest.mkdir()
    shutil.copytree(origin, dest/"predecessor")
    assert check(dest/"predecessor", parameter, selected, current) == record
    record["collector_sha256"] = sha(__file__)
    save(dest/"prior-record.json", record)
    save(dest/"manifest.json", {str(f.relative_to(dest)):sha(f) for f in dest.rglob("*")
                               if f.is_file() and f != dest/"manifest.json"})
    print("VEDAK COMPLETE PREDECESSOR PRESERVED", parameter, flush=True)
