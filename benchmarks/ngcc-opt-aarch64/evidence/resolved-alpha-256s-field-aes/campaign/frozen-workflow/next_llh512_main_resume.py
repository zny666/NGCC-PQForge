"""Isolated LLH-512 main rebuild after the observed cross-profile snapshot race."""
import fcntl
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
from next_pair import H, R, budget, save, sha
import next_hash_direct_release as shared
from next_llh_model import digest

parameter = "LLH-512"
_, trial = shared.selected("llhshort", parameter)
record = shared.acceptance(trial, parameter)
dest = shared.destination(parameter)
shared.check_seal(dest)
assert json.loads((dest/"publication.json").read_text())["state"] == "SOURCE_STAGED"
assert not (trial.lane/parameter/"main-verification.json").exists()
base = trial.lane/"main-source-stable"/parameter
assert not base.exists()
spec = importlib.util.spec_from_file_location("llh512_stable_main_arm", R/"tools/arm_optimization.py")
arm = importlib.util.module_from_spec(spec)
sys.path.insert(0, str(R/"tools"))
spec.loader.exec_module(arm)
arm.subprocess.check_output = lambda argv, **kw: budget.run(
    argv, check=True, stdout=subprocess.PIPE, **kw).stdout
with (H.parent/"main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease, fcntl.LOCK_EX)
    arm.build(trial.identity, [parameter], base/"work", base/"build", jobs=1)
receipt = json.loads((base/"build"/(trial.identity+".build.json")).read_text())
closure = shared.dependencies(trial.lane/parameter/"release-acceptance",
    "dependencies-main-source-stable",
    (base/"build"/(trial.identity+".build.log")).read_text().splitlines(), base/"work"/trial.identity)
expected = record["compiler_dependencies"]["candidate"]
bindings = {}
for path, value in closure.items():
    source = Path(path)
    choices = [source]
    if source.is_relative_to(R):
        choices.append(shared.root_for(trial, "candidate")/source.relative_to(R))
    if source.is_relative_to(base/"work"):
        choices.append(trial.lane/"candidate"/parameter/"work"/source.relative_to(base/"work"))
    match = next((str(c.resolve()) for c in choices if str(c.resolve()) in expected), None)
    assert match and expected[match] == value, (path, match)
    bindings[path] = dict(accepted=match, sha256=value)
accepted = json.loads((trial.lane/"candidate"/parameter/"build"/(trial.identity+".build.json")).read_text())
for key in ("compile_flags", "cxxflags", "assembly_flags"):
    assert receipt[key].replace(str(R), "<ROOT>") == accepted[key].replace(
        str(shared.root_for(trial, "candidate")), "<ROOT>")


class Proxy(shared.MainTrial):
    def module(self, p, side):
        if side == "main":
            return base/"build/modules"/trial.identity/"lib"/("lib"+p+".so")
        return self.original.module(p, side)


proxy = Proxy(trial)
if not (trial.lane/"abi.dylib").exists():
    shutil.copy2(trial.lane/parameter/"release-acceptance/abi.dylib", trial.lane/"abi.dylib")
fingerprints = shared.verify(proxy, parameter, lambda message, bits: digest(message, bits, 64), 512, 512, "main")
assert fingerprints == json.loads((trial.lane/parameter/"api-candidate.json").read_text())["runner_fingerprints"]
shared.kat(proxy, parameter, "main")
assert shared.kat_records(sorted((trial.lane/parameter/"kat-main").glob("KAT_*.txt"))) == 4100
with (H.parent/"main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease, fcntl.LOCK_EX)
    publication = json.loads((dest/"publication.json").read_text())
    for rel, value in publication["staged_source_sha256"].items():
        assert sha(R/rel) == value
    for path, value in closure.items():
        assert sha(path) == value
    for rel, value in receipt["inputs_sha256"].items():
        assert sha(Path(receipt["source_snapshot"])/rel) == sha(R/rel) == value
    report = dict(status="PASS", workflow=shared.WORKFLOW, actual_workspace=str(R),
        accepted_compiled_dependencies_equal=True, bindings=bindings, flags_equal=True,
        library_sha256=sha(proxy.module(parameter, "main")),
        helper_sha256=sha(shared.__file__), resume_helper_sha256=sha(__file__),
        resume_helper_name=Path(__file__).name, main_library_path=str(proxy.module(parameter, "main")),
        preserved_failed_build=str(trial.lane/"main"/parameter),
        build_source_snapshot_locked=True)
    (dest/"main-workspace").mkdir()
    save(dest/"main-workspace/verified.json", report)
    for source, name in ((base/"build"/(trial.identity+".build.json"), "build.json"),
                         (base/"build"/(trial.identity+".build.log"), "build.log"),
                         (trial.lane/parameter/"api-main.json", "api.json")):
        shared.copy_text(source, dest/"main-workspace"/name)
    shared.copy_text(Path(__file__), dest/"tools"/Path(__file__).name)
    for rel in receipt["inputs_sha256"]:
        shared.copy_text(Path(receipt["source_snapshot"])/rel, dest/"main-workspace/source"/rel)
    for path in (trial.lane/parameter/"kat-main").glob("KAT_*.txt"):
        shared.copy_text(path, dest/"generated-kat/main"/path.name)
    shared.seal(dest)
    save(trial.lane/parameter/"main-verification.json", report)
print("LLH512 ISOLATED ACTUAL MAIN VERIFIED", flush=True)
