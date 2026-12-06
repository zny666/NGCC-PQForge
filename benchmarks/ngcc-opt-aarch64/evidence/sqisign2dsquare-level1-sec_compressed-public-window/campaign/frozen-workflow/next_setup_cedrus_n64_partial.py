"""Freeze an installed N64 kernel and replace only its proven partial C."""
import csv
import json
import shutil
import sys
from next_pair import H, R, paths, sha, save

name = sys.argv[1]
assert name in ("cedrus512f","cedrus512s")
identity, parameter, lane = paths(name)
variant = name[6:]
draft = H / (name + ("-partial-draft" if name=="cedrus512f" else "-singleton-draft"))
origin = json.loads((draft / "draft-origin.json").read_text())
proof = json.loads((draft / "draft-model-verification.json").read_text())
source = R / "vendor/ngcc-opt-aarch64/sign-03/private" / variant / "cedrusc_batch.c"
assert sha(source) == origin["source_sha256"]
assert sha(draft / "cedrusc_batch.c") == proof["source_sha256"] == origin["kernel_sha256"]
assert proof["status"] == "PASS"
assert proof["model_sha256"] == sha(H / "next_cedrus_n64_model.py")
assert proof["parameter_header_sha256"] == sha(origin["parameter_header"])
assert proof["constants_sha256"] == sha(H / "cedrus384_constants.c")
assert proof["model_link_tag"] == "draft-model-link"
if name=="cedrus512s":
    from next_cedrus_fors_prior import collect
    rows=list(csv.DictReader((R/"benchmarks/ngcc-opt-aarch64/comparison.csv").open()))
    old=next(r for r in rows if r["candidate_id"]==identity and
             r["parameter"]==parameter and r["operation"]=="end_to_end")
    collect(old)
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
shutil.copy2(draft / "cedrusc_batch.c", base / "private" / variant / "cedrusc_batch.c")
before = lane / "installed/project/vendor/ngcc-opt-aarch64" / identity
diffs = [str(p.relative_to(base)) for p in base.rglob("*") if p.is_file() and
         p.read_bytes() != (before / p.relative_to(base)).read_bytes()]
assert diffs == [f"private/{variant}/cedrusc_batch.c"]
save(lane / "selection.json", {"schema": 1, "candidates": [
    {"id": identity, "parameters": [parameter], "backends": ["reference"]}]})
save(lane / "source-preservation.json", dict(status="PASS", changed_files=diffs,
    descriptor_unchanged=True, shared_assembly_unchanged=True, draft_origin=origin,
    change=origin["changed_scope"]))
save(lane / "frozen-inputs.json", dict(reference_receipt=sha(R / "vendor/ngcc/upstream.json"),
    reference_root=str(R / "vendor/ngcc"), sources={
        str(p.relative_to(lane)): sha(p) for side in ("installed", "candidate")
        for p in (lane / side / "project").rglob("*") if p.is_file() and not p.is_symlink()},
    note="Sparse single-kernel snapshot of installed N64 batching with independent guarded proof."))
print("CEDRUS N64 PARTIAL STAGED", name, flush=True)
