"""Finish an observed-complete main verification through sealed evidence and release."""
import json
from pathlib import Path
import sys
from next_pair import budget, save, sha
from next_hash_direct_release import selected, destination, release
from next_hash_direct_report_evidence import validate


def finish(kind, parameter):
    _, trial = selected(kind, parameter)
    work = trial.lane/parameter
    main = json.loads((work/"main-verification.json").read_text())
    assert main["status"] == "PASS"
    main_library = Path(main["main_library_path"]) if "main_library_path" in main else (
        trial.lane/"main"/parameter/"build/modules"/trial.identity/"lib"/("lib"+parameter+".so"))
    assert sha(main_library) == main["library_sha256"]
    dest = destination(parameter)
    with budget.slot():
        before = validate(dest, released=False)
    save(work/"sealed-pre-release-check.json", dict(status="PASS", validation=before,
        manifest_sha256=sha(dest/"manifest.json"), helper_sha256=sha(__file__)))
    release(kind, parameter)
    with budget.slot():
        after = validate(dest, released=True)
    save(work/"sealed-release-check.json", dict(status="PASS", validation=after,
        manifest_sha256=sha(dest/"manifest.json"), helper_sha256=sha(__file__)))
    print("HASH DIRECT SEALED FINAL RELEASE PASS", parameter,
          "RAW", after["raw_records"], "PRIOR", after["prior_raw_records"], flush=True)


if __name__ == "__main__":
    finish(*sys.argv[1:])
