"""Finalize a completed wave with separately retained PIKE recovery evidence."""
import fcntl
import json
from pathlib import Path
import traceback
from next_pair import H, PY, R, budget, paths, run, save, sha

WORK = H / "final-report-recovery-01"


def load(path):
    return json.loads(path.read_text())


def main():
    # Invoke only after automatic exit events for every original owner.
    WORK.mkdir()
    try:
        original = H / "final-report-exit-continuation/summary.json"
        assert load(original)["status"] == "FAIL"
        wave_path = H / "continuous-supervision-wave-01/summary.json"
        wave = load(wave_path)
        release_path = H / "hash-exit-continuation/summary.json"
        assert load(release_path)["status"] == "PASS"
        assert wave["status"] == "PARTIAL"
        assert set(wave["failures"]) <= {"pike2-acceptance", "pike3-acceptance"}
        assert len(wave["jobs"]) == 30
        recovery = []
        for job in wave["jobs"]:
            lane = wave_path.parent / job["job"]
            for step in job["completed_steps"]:
                assert load(lane / f"step-{step:02d}.exit.json")["exit"] == 0
            if job["status"] == "PASS":
                assert len(job["completed_steps"]) == len(job["commands"])
                continue
            assert job["status"] == "FAIL"
            failed = lane / f"step-{len(job['completed_steps']):02d}.exit.json"
            assert load(failed)["exit"] != 0
            name = job["job"].split("-")[0]
            trial = paths(name)[2]
            validation = trial / "normal-recovery-validation.json"
            publication = trial / "normal-recovery-publication.json"
            assert load(validation)["status"] == load(publication)["status"] == "PASS"
            assert load(validation)["original_failure_preserved"]
            assert load(validation)["malformed_input_assertions_remain"]
            recovery.append(dict(job=job["job"], failed_receipt=str(failed),
                failed_receipt_sha256=sha(failed), validation=str(validation),
                validation_sha256=sha(validation), publication=str(publication),
                publication_sha256=sha(publication),
                decision=load(validation)["decision"],
                scope="Normal-input acceptance and isolated malformed-input behavior parity; reference assertions remain."))
        frozen = {str(p): sha(p) for p in (original, wave_path, release_path)}
        save(WORK / "plan.json", dict(original_owner_records=frozen,
            recovered_jobs=recovery, native_limit=4, jobs_per_build=1))
        run(WORK, "report-preflight", [PY, "-B", H / "next_hash_report_integration.py", "preflight"])
        run(WORK, "report-install", [PY, "-B", H / "next_hash_report_integration.py", "install"])
        with budget.slot():
            with (H.parent / "main-publication.lock").open("a+b") as lease:
                fcntl.flock(lease, fcntl.LOCK_EX)
                run(WORK, "report-generate", [PY, "-B", "/tmp/pqforge_progress.py"])
        audit = load(R.parent / "deliverables/pqforge-acceleration/audit.json")
        assert audit["errors"] == audit["unpaired"] == []
        assert audit["candidates"] == 119 and audit["parameters"] == 589
        run(WORK, "document-prepare", [PY, "-B", H / "next_hash_document_refresh.py", "prepare"])
        run(WORK, "document-install", [PY, "-B", H / "next_hash_document_refresh.py", "install"])
        assert all(sha(path) == digest for path, digest in frozen.items())
        save(WORK / "summary.json", dict(status="PASS", audit=audit,
            documents=load(H / "final-document-draft/manifest.json"),
            original_owner_records=frozen, recovered_jobs=recovery,
            original_failures_preserved=True))
        print("RECOVERED FINAL REPORT AND DOCUMENTATION COMPLETE", flush=True)
    except Exception:
        save(WORK / "summary.json", dict(status="FAIL",
            traceback=traceback.format_exc(), completed_work_preserved=True))
        raise


if __name__ == "__main__":
    main()
