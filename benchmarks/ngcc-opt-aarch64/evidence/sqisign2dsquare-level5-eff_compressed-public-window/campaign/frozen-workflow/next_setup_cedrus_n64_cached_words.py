"""Freeze an accepted N64 kernel and replace only its proved address cache."""
import fcntl
import json
import shutil
import sys
from next_pair import H, R, C, paths, sha, save

name = sys.argv[1]
assert len(sys.argv) == 2 and name in ("cedrus512f", "cedrus512s")
identity, parameter, lane = paths(name)
assert lane.name.endswith("r72" if name == "cedrus512f" else "r73")
draft = H / (name + "-cached-words-draft")
proof = json.loads((draft / "draft-model-verification.json").read_text())
origin = json.loads((draft / "draft-origin.json").read_text())
assert proof["status"] == "PASS" and proof["cached_kernel_guard_alias_cases"] == 40
assert proof["guarded_batch_cases"] == 160 and proof["captured_leaves"] == 8
assert proof["model_sha256"] == sha(H / "next_cedrus_n64_model.py")
assert proof["constants_sha256"] == sha(H / "cedrus384_constants.c")
assert proof["source_sha256"] == origin["kernel_sha256"] == sha(draft / "cedrusc_batch.c")
assert proof["parameter_header_sha256"] == origin["parameter_header_sha256"] == sha(origin["parameter_header"])
assert proof["coordinator_sha256"] == sha(H / "next_cedrus_n64_cached_words_model.py")
assert origin["transformation_sha256"] == sha(H / "next_cedrus_n64_cached_words_draft.py")
with (H.parent / "main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease, fcntl.LOCK_EX)
    assert sha(origin["source"]) == origin["source_sha256"]
    source_proof = H / (name + ("-partial-draft" if name == "cedrus512f" else "-singleton-draft")) / "draft-model-verification.json"
    assert sha(source_proof) == origin["base_proof_sha256"]
    installed = R / "vendor/ngcc-opt-aarch64/sign-03/private" / name[6:] / "cedrusc_batch.c"
    assert sha(installed) == origin["source_sha256"]
    prior_suffix = "-partial-batch-wots" if name == "cedrus512f" else "-singleton-seed-prefix-wots"
    prior = R / "benchmarks/ngcc-opt-aarch64/evidence" / (parameter.lower() + prior_suffix)
    assert json.loads((prior / "main-workspace/verified.json").read_text())["status"] == "PASS"
    previous_round = "r56" if name == "cedrus512f" else "r57"
    assert json.loads((C / f"{name}-breadth-{previous_round}/prior-raw-preservation.exit.json").read_text())["exit"] == 0
    lane.mkdir()
    for filename in ("draft-model-verification.json", "draft-model-link.log",
                     "draft-model-link.command.json", "draft-model-link.exit.json"):
        shutil.copy2(draft / filename, lane / filename)
    shutil.copy2(H / "cedrus384_constants.c", lane / "cedrus384_constants.c")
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
    relative = "private/" + name[6:] + "/cedrusc_batch.c"
    shutil.copy2(draft / "cedrusc_batch.c", base / relative)
    diffs = [str(p.relative_to(base)) for p in base.rglob("*") if p.is_file()
             and p.read_bytes() != (before / p.relative_to(base)).read_bytes()]
    assert diffs == [relative]
    save(lane / "selection.json", {"schema": 1, "candidates": [
        {"id": identity, "parameters": [parameter], "backends": ["reference"]}]})
    save(lane / "source-preservation.json", dict(status="PASS", changed_files=diffs,
        descriptor_unchanged=True, shared_assembly_unchanged=True, draft_origin=origin,
        change=origin["changed_scope"]))
    save(lane / "frozen-inputs.json", dict(reference_receipt=sha(R / "vendor/ngcc/upstream.json"),
        reference_root=str(R / "vendor/ngcc"), sources={
            str(p.relative_to(lane)): sha(p) for side in ("installed", "candidate")
            for p in (lane / side / "project").rglob("*") if p.is_file() and not p.is_symlink()},
        note="Sparse kernel-only snapshots captured together under publication lock."))
print("CEDRUS N64 CACHED WORDS STAGED", name, flush=True)
