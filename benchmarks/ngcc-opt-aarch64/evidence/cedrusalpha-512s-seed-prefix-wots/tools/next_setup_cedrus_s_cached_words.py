"""Freeze accepted Cedrus source and replace only its guarded word cache."""
import fcntl
import json
import shutil
import sys
from next_pair import H, R, C, paths, sha, save

name = sys.argv[1] if len(sys.argv) == 2 else "cedrus160s"
assert len(sys.argv) <= 2 and name in ("cedrus160s", "cedrus256f", "cedrus256s")
identity, parameter, lane = paths(name)
assert lane.name.endswith({"cedrus160s":"r61","cedrus256f":"r66","cedrus256s":"r67"}[name])
draft = H / (name + "-cached-words-draft")
proof = json.loads((draft / "cached-model-verification.json").read_text())
origin = json.loads((draft / "draft-origin.json").read_text())
assert proof["status"] == "PASS" and proof["cached_kernel_guard_alias_cases"] == 40
assert proof["guarded_batch_cases"] == 160 and proof["captured_leaves"] == 8
assert proof["model_sha256"] == sha(H / "next_cedrus_model.py")
assert proof["support_sha256"] == sha(H / "cedrus_partial_support.c")
assert proof["parameter_header_sha256"] == sha(origin["parameter_header"])
assert proof["source_sha256"] == origin["kernel_sha256"] == sha(draft / "cedrusc_batch.c")
with (H.parent / "main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease, fcntl.LOCK_EX)
    assert sha(origin["source"]) == origin["source_sha256"]
    prior = R / "benchmarks/ngcc-opt-aarch64/evidence" / ("cedrusc-" + name[6:] + "-batch-wots")
    assert json.loads((prior / "main-workspace/verified.json").read_text())["status"] == "PASS"
    if name=="cedrus256f":
        manifest=json.loads((prior/"manifest.json").read_text())
        previous=[rel for rel in manifest if rel.startswith("previous/")]
        assert previous
        for rel in previous:
            assert sha(prior/rel)==manifest[rel]
    else:
        previous_round="r30" if name=="cedrus160s" else "r39"
        assert json.loads((C / (name+"-breadth-"+previous_round) / "prior-raw-preservation.exit.json").read_text())["exit"] == 0
    lane.mkdir()
    for filename in ("cached-model-verification.json", "cached-model-link-with-utils.log",
                     "cached-model-link-with-utils.command.json", "cached-model-link-with-utils.exit.json"):
        shutil.copy2(draft / filename, lane / filename)
    for side in ("installed", "candidate"):
        root = lane / side / "project"
        root.mkdir(parents=True)
        for folder in ("tools", "src", "include", "cmake", "tests", "metadata"):
            shutil.copytree(R / folder, root / folder, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        shutil.copy2(R / "CMakeLists.txt", root / "CMakeLists.txt")
        (root / "vendor").mkdir()
        (root / "vendor/ngcc").symlink_to(R / "vendor/ngcc", target_is_directory=True)
        base = root / "vendor/ngcc-opt-aarch64" / identity
        base.parent.mkdir()
        shutil.copytree(R / "vendor/ngcc-opt-aarch64" / identity, base)
        shutil.copytree(R / "vendor/ngcc-opt-aarch64/_shared/sm3", base.parent / "_shared/sm3")
    base = lane / "candidate/project/vendor/ngcc-opt-aarch64" / identity
    before = lane / "installed/project/vendor/ngcc-opt-aarch64" / identity
    relative = "private/"+name[6:]+"/cedrusc_batch.c"
    shutil.copy2(draft / "cedrusc_batch.c", base / relative)
    diffs = [str(p.relative_to(base)) for p in base.rglob("*") if p.is_file()
             and p.read_bytes() != (before / p.relative_to(base)).read_bytes()]
    assert diffs == [relative]
    save(lane / "selection.json", {"schema": 1, "candidates": [
        {"id": identity, "parameters": [parameter], "backends": ["reference"]}]})
    save(lane / "source-preservation.json", dict(status="PASS", changed_files=diffs,
        descriptor_unchanged=True, shared_assembly_unchanged=True, draft_origin=origin))
    save(lane / "frozen-inputs.json", dict(reference_receipt=sha(R / "vendor/ngcc/upstream.json"),
        reference_root=str(R / "vendor/ngcc"), sources={
            str(p.relative_to(lane)): sha(p) for side in ("installed", "candidate")
            for p in (lane / side / "project").rglob("*") if p.is_file() and not p.is_symlink()},
        note="Sparse kernel-only snapshots captured together under publication lock."))
print("CEDRUS CACHED WORDS STAGED", name, flush=True)
