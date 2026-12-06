"""Continue completed PIKE failure with separately documented mutation probes."""
import json
from pathlib import Path
import sys
from next_pair import H, PY, paths, formal, candidate, run, save, sha
from next_pike_support import check as support_check
from next_pike_normal_replay import check as normal_check
from next_review import review, closure


def normal(name, side, bound):
    lane = paths(name)[2]
    tag = "api-normal-" + side + ("-bound" if bound else "")
    receipt = lane / (tag + ".exit.json")
    if receipt.exists():
        assert json.loads(receipt.read_text())["exit"] == 0
    else:
        normal_check(name, side, bound)


def combined(name, side, bound):
    lane = paths(name)[2]
    normal(name, side, False)
    if bound:
        normal(name, side, True)
    if name == "pike2" and side == "candidate":
        work = H / "pike-isolated-mutation-parity-01"
    else:
        work = H / (name + "-isolated-mutations-" + side + "-01")
        if not (work / "result.json").exists():
            run(lane, "isolated-mutations-" + side, [
                PY, "-B", H / "next_pike_separate_mutations.py", "main", name, side])
    result = json.loads((work / "result.json").read_text())
    assert result["status"] == "PASS" and result["mutation_pairs"] == 18
    assert result["immutable_inputs_unchanged"]
    manifest = json.loads((work / "manifest.json").read_text())
    assert all(sha(work / rel) == digest for rel, digest in manifest.items())
    inputs = json.loads((work / "plan.json").read_text())["immutable_inputs_sha256"]
    api_path = lane / ("api-normal-" + side + ("-bound" if bound else "") + ".json")
    api = json.loads(api_path.read_text())
    assert all(inputs[entry["path"]] == entry["sha256"] == sha(entry["path"])
               for entry in api["libraries"])
    api["isolated_ciphertext_mutations_required"] = False
    api["isolated_ciphertext_mutation_evidence"] = dict(
        result_path=str(work / "result.json"), result_sha256=sha(work / "result.json"),
        manifest_sha256=sha(work / "manifest.json"), mutation_pairs=18,
        matching_reference_assertions=sum(r["exit"] != 0 for r in result["records"]),
        exact_return_and_drng_pairs=sum(r["exit"] == 0 for r in result["records"]))
    api["normal_replay_receipt_sha256"] = sha(api_path)
    api["ciphertext_mutation_parity_checks"] = 18
    api["scope"] += " Separate child processes establish exact outputs/DRNG or exact native assertion parity for mutated ciphertexts."
    destination = lane / ("api-" + side + ("-bound" if bound else "") + ".json")
    assert not destination.exists()
    save(destination, api)


def validate(name):
    lane = paths(name)[2]
    support_check(lane)
    failed = lane / "api-candidate.exit.json"
    assert json.loads(failed.read_text())["exit"] == 250
    save(lane / "normal-recovery-plan.json", dict(
        original_failed_exit_sha256=sha(failed),
        original_failed_log_sha256=sha(lane / "api-candidate.log"),
        preserved_original_helpers=True, native_limit=4,
        mutation_probe_semantics="behavior parity, including observable reference assertions"))
    combined(name, "candidate", False)
    formal(name)
    review(name)
    combined(name, "candidate", True)
    combined(name, "current", True)
    run(lane, "current-provenance", [PY, "-B", H / "next_current_receipt.py", name])
    run(lane, "reference-closure", [PY, "-B", H / "next_reference_closure.py", name])
    if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
        candidate(name, parent=True)
        combined(name, "parent", True)
        closure(name)
    run(lane, "archive-workflow", [PY, "-B", H / "next_archive_trial.py", name])
    support_check(lane)
    save(lane / "normal-recovery-validation.json", dict(
        status="PASS", decision=json.loads((lane / "timing-review.json").read_text())["decision"],
        original_failure_preserved=True, malformed_input_assertions_remain=True))
    print("PIKE RECOVERY VALIDATED", name, flush=True)


if __name__ == "__main__":
    action, name = sys.argv[1:]
    assert action == "validate" and name in ("pike2", "pike3")
    validate(name)
