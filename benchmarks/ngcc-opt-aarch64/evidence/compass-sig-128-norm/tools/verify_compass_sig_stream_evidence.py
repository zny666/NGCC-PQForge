"""Read-only verification of sealed COMPASS signature matrix-stream releases."""
import gzip
import hashlib
import json
import math
import re
import statistics
from pathlib import Path

WORKFLOW = "signature-compass-matrix-stream"
OPS = ("keygen", "sign", "verify", "end_to_end")
SIDES = ("reference", "current", "candidate", "parent", "main")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    return json.loads(Path(path).read_text())


def summarize(values):
    assert len(values) == 90 and all(math.isfinite(v) and v > 0 for v in values)
    ordered = sorted(values)
    position = 89 * .95
    index = int(position)
    return dict(samples=90, mean_us=statistics.mean(values)/1000,
                median_us=statistics.median(values)/1000,
                p95_us=(ordered[index]+(ordered[index+1]-ordered[index])*(position-index))/1000,
                stdev_us=statistics.stdev(values)/1000,
                min_us=ordered[0]/1000, max_us=ordered[-1]/1000)


def recompute(directory, identity, parameter):
    assert identity == "sign-06" and parameter in tuple(f"COMPASS-SIG-{n}" for n in (128, 256, 384, 512))
    arrays = {c: {s: {op: [] for op in OPS} for s in SIDES[:3]} for c in ("wall", "cpu")}
    hashes, fingerprints = {}, None
    for side in SIDES[:3]:
        for batch in range(3):
            tag = f"formal-{side}-{batch}"
            path = Path(directory)/(tag+".json")
            raw = load(path)
            assert (raw["id"], raw["instance"]) == (identity, parameter)
            assert raw["complete"] is True and raw["validation"] == "pass"
            assert (raw["samples"], raw["worker_threads"], raw["message_bytes"],
                    raw["unit"], raw["hash_repetitions"]) == (30, 1, 56, "ns", 1)
            assert raw["actual_backend"] == ("Reference_Implementation" if side == "reference" else "AArch64_Assembly")
            assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
            if fingerprints is None:
                fingerprints = raw["public_case_fnv1a64"]
            assert len(fingerprints) == 30 and fingerprints == raw["public_case_fnv1a64"]
            for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
                assert len(raw[key]) == 30
                for row in raw[key]:
                    assert set(row) == set(OPS[:-1])
                    for op in OPS[:-1]:
                        arrays[clock][side][op].append(row[op])
                    arrays[clock][side]["end_to_end"].append(sum(row.values()))
            hashes[tag] = sha(path)
    result = {c: {s: {op: summarize(v) for op, v in rows.items()} for s, rows in sides.items()}
              for c, sides in arrays.items()}
    promote = True
    for clock in result:
        for side in ("reference", "current"):
            for metric in ("mean_us", "median_us"):
                gain = 100*(1-result[clock]["candidate"]["end_to_end"][metric]/result[clock][side]["end_to_end"][metric])
                promote &= gain >= 1 if clock == "wall" else gain > 0
        result[clock]["installed"] = result[clock]["current"]
    return result, hashes, fingerprints, "PROMOTE" if promote else "HOLD"


def validate(directory, workflow=WORKFLOW, previous_validator=None):
    d = Path(directory)
    manifest = load(d/"manifest.json")
    assert set(manifest) == {str(p.relative_to(d)) for p in d.rglob("*") if p.is_file() and p.name != "manifest.json"}
    for rel, value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(d/rel) == value, rel
    pub = load(d/"publication.json")
    assert (pub["workflow"], pub["state"], pub["decision"]) == (workflow, "RELEASED", "PROMOTE")
    st, hashes, fp, decision = recompute(d/"raw", pub["candidate_id"], pub["parameter"])
    assert decision == "PROMOTE" and st == pub["statistics"]
    a = load(d/"acceptance.json")
    assert a["status"] == "PASS" and a["actual_main_verified"]
    assert a["statistics"] == st and a["raw_sha256"] == hashes and a["fingerprints"] == fp
    assert load(d/"parent-review.json")["raw_sha256"] == hashes
    assert set(a["closures"]) == set(SIDES)
    for side, closure in a["closures"].items():
        for path, value in closure.items():
            assert sha(d/"compiled-closure"/side/path.lstrip("/")) == value
    candidate = load(d/"candidate/build.json")
    original = load(d/"current/independent-api.json")
    for side in SIDES[1:]:
        build = load(d/side/"build.json")
        assert build["build_exit"] == 0 and build["modules"][0]["sha256"] == a["modules"][side]
        for rel, value in build["inputs_sha256"].items():
            assert sha(d/side/"source"/rel) == value
        if side in ("parent", "main"):
            assert build["inputs_sha256"] == candidate["inputs_sha256"]
        assert a["normalized_flags"][side] == a["normalized_flags"]["candidate"]
        api = load(d/side/"independent-api.json")
        assert api["status"] == "PASS" and api["fingerprints"] == fp
        assert api["records"] == original["records"] and len(api["records"]) == 46
        label = "candidate" if side in ("parent", "main") else side
        assert api["libraries"][label] == a["modules"][side]
        assert api["transform_integer_checks"] == (1770 if pub["parameter"].endswith(("-128", "-256")) else 3306)
        sampler = load(d/side/"matrix-sampler-oracle.json")
        assert sampler["status"] == "PASS" and sampler["checks"] == 777
        assert sampler["exact_page_bounds"] and sampler["independent_hashlib_sm3"]
        assert sampler["module_sha256"][label] == a["modules"][side]
    for side in SIDES:
        kat = load(d/"generated-kat"/side/"receipt.json")
        assert kat["status"] == "pass" and kat["exit_code"] == 0
        assert kat["module_sha256"] == a["modules"][side]
        assert kat["generated_sha256"] == a["full_kat_sha256"]
    for name, value in a["full_kat_sha256"].items():
        content = gzip.decompress((d/"generated-kat/shared"/(name+".gz")).read_bytes())
        submitted = gzip.decompress((d/"submitted-kat"/(name+".gz")).read_bytes())
        assert content == submitted and hashlib.sha256(content).hexdigest() == value
        counts = re.findall(rb"^Count = (\d+)$", content, re.M)
        assert counts == [str(i).encode() for i in range(a["submitted_kat_records"][name])]
    if previous_validator is not None:
        return previous_validator(d, pub)
    rows = load(d/"previous/table-rows.json")
    assert len(rows) == 4
    entry = next(r for r in load(d/"previous/results.json")["results"] if r["parameter"] == pub["parameter"])
    arrays = {op: [] for op in OPS}
    for rec in entry["records"]:
        path = d/"previous/raw"/Path(rec["raw"]).name
        assert sha(path) == rec["sha256"]
        if rec["kind"] != "optimized":
            continue
        raw = load(path)
        assert raw["complete"] and raw["validation"] == "pass"
        for sample in raw["measurements"]:
            for op in OPS[:-1]:
                arrays[op].append(sample[op])
            arrays["end_to_end"].append(sum(sample.values()))
    for row in rows:
        stat = summarize(arrays[row["operation"]])
        for key in ("mean_us", "median_us"):
            assert abs(float(row[key])-stat[key]) < 1.1e-6
    return dict(parameter=pub["parameter"], raw_records=9, prior_raw_records=len(entry["records"]))


if __name__ == "__main__":
    import sys
    print(json.dumps(validate(sys.argv[1]), indent=2))
