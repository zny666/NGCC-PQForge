"""Complete actual-main acceptance with immutable non-main library resolution."""
import fcntl
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from next_pair import H, R, budget, run, save, sha
import next_hash_direct_release as shared
import next_mofang_release_adapter as adapter


def main(parameter):
    assert parameter in adapter.PARAMETERS
    _, trial = shared.selected("mofang", parameter)
    record = shared.acceptance(trial, parameter)
    dest = shared.destination(parameter)
    shared.check_seal(dest)
    assert json.loads((dest / "publication.json").read_text())["state"] == "SOURCE_STAGED"
    assert not (trial.lane / parameter / "main-verification.json").exists()
    failed = H / "hash-finalization-mofang" / parameter
    assert json.loads((failed / "actual-main.exit.json").read_text())["exit"] != 0
    assert "RecursionError: maximum recursion depth exceeded" in (
        failed / "actual-main.log").read_text()
    base = trial.lane / "main-resolver-recovery-01" / parameter
    assert not base.exists()
    frozen_resolver = adapter.original.module
    original_files = {
        str(path): sha(path) for path in (
            failed / "actual-main.log", failed / "actual-main.exit.json",
            failed / "actual-main.command.json", failed / "result.json",
            trial.lane / "main" / parameter / "build/hash-19.build.json",
            trial.lane / "main" / parameter / "build/hash-19.build.log",
        )
    }
    spec = importlib.util.spec_from_file_location(
        "mofang_recovery_arm", R / "tools/arm_optimization.py")
    arm = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(R / "tools"))
    spec.loader.exec_module(arm)
    arm.subprocess.check_output = lambda argv, **kw: budget.run(
        argv, check=True, stdout=subprocess.PIPE, **kw).stdout
    with (H.parent / "main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        arm.build(trial.identity, [parameter], base / "work", base / "build", jobs=1)
    receipt = json.loads((base / "build/hash-19.build.json").read_text())
    assert receipt["build_exit"] == 0
    closure = shared.dependencies(
        trial.lane / parameter / "release-acceptance",
        "dependencies-main-resolver-recovery-01",
        (base / "build/hash-19.build.log").read_text().splitlines(),
        base / "work" / trial.identity)
    expected = record["compiler_dependencies"]["candidate"]
    bindings = {}
    for path, value in closure.items():
        source = Path(path)
        choices = [source]
        if source.is_relative_to(R):
            choices.append(shared.root_for(trial, "candidate") / source.relative_to(R))
        if source.is_relative_to(base / "work"):
            choices.append(trial.lane / "candidate" / parameter / "work" /
                           source.relative_to(base / "work"))
        match = next((str(c.resolve()) for c in choices
                      if str(c.resolve()) in expected), None)
        assert match and expected[match] == value, (path, match)
        bindings[path] = dict(accepted=match, sha256=value)
    accepted = json.loads((
        trial.lane / "candidate" / parameter / "build/hash-19.build.json").read_text())
    for key in ("compile_flags", "cxxflags", "assembly_flags"):
        assert receipt[key].replace(str(R), "<ROOT>") == accepted[key].replace(
            str(shared.root_for(trial, "candidate")), "<ROOT>")

    class Proxy(shared.MainTrial):
        def module(self, p, side):
            if side == "main":
                assert p == parameter
                return base / "build/modules/hash-19/lib" / ("lib" + p + ".so")
            return frozen_resolver(p, side)

    proxy = Proxy(trial)
    for side in ("reference", "current", "candidate"):
        assert proxy.module(parameter, side) == trial.module(parameter, side)
    fingerprints = adapter.actual_api(proxy, parameter)
    assert adapter.original.module is frozen_resolver
    assert fingerprints == json.loads((trial.lane / parameter /
        "independent-acceptance/acceptance.json").read_text())["runner_replay"][0]["fingerprints"]
    out = trial.lane / parameter / "kat-main"
    out.mkdir()
    run(trial.lane / parameter, "kat-main", [
        trial.lane / parameter / "independent-acceptance/ngcc_kat",
        "--out-dir", out, "--count", "100", "--timeout", "0",
        proxy.module(parameter, "main")], allowed=(0, 2))
    kats = sorted(out.glob("KAT_*.txt"))
    assert shared.kat_records(kats) == record["generated_kat_records"]
    assert {p.name: sha(p) for p in kats} == record["generated_kat_hashes"]
    with (H.parent / "main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        publication = json.loads((dest / "publication.json").read_text())
        for rel, value in publication["staged_source_sha256"].items():
            assert sha(R / rel) == value
        for path, value in closure.items():
            assert sha(path) == value
        for rel, value in receipt["inputs_sha256"].items():
            assert sha(Path(receipt["source_snapshot"]) / rel) == sha(R / rel) == value
        assert all(sha(path) == value for path, value in original_files.items())
        report = dict(
            status="PASS", workflow=shared.WORKFLOW, actual_workspace=str(R),
            accepted_compiled_dependencies_equal=True, bindings=bindings,
            flags_equal=True, library_sha256=sha(proxy.module(parameter, "main")),
            helper_sha256=sha(shared.__file__),
            resume_helper_sha256=sha(__file__), resume_helper_name=Path(__file__).name,
            main_library_path=str(proxy.module(parameter, "main")),
            build_source_snapshot_locked=True,
            fixed_non_main_resolver=True, original_failure_records=original_files,
            preserved_failed_build=str(trial.lane / "main" / parameter))
        (dest / "main-workspace").mkdir()
        save(dest / "main-workspace/verified.json", report)
        for source, name in (
            (base / "build/hash-19.build.json", "build.json"),
            (base / "build/hash-19.build.log", "build.log"),
            (trial.lane / parameter / "api-main.json", "api.json"),
            (trial.lane / parameter / "abi-main.json", "abi.json"),
        ):
            shared.copy_text(source, dest / "main-workspace" / name)
        shared.copy_text(Path(__file__), dest / "tools" / Path(__file__).name)
        for rel in receipt["inputs_sha256"]:
            shared.copy_text(Path(receipt["source_snapshot"]) / rel,
                             dest / "main-workspace/source" / rel)
        for path in kats:
            shared.copy_text(path, dest / "generated-kat/main" / path.name)
        for index, path in enumerate(original_files):
            shared.copy_text(Path(path), dest / "main-recovery/failed" /
                             f"{index:02d}-{Path(path).name}")
        save(dest / "main-recovery/record.json", report)
        shared.seal(dest)
        save(trial.lane / parameter / "main-verification.json", report)
    print("MOFANG RESOLVER RECOVERY ACTUAL MAIN VERIFIED", parameter, flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
