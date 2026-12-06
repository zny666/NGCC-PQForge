"""Publish recovered PIKE acceptance and retain isolated mutation raw evidence."""
import fcntl
import hashlib
import json
from pathlib import Path
import sys
from next_pair import H, PY, R, paths, candidate, run, save, sha, evidence_folder
from next_pike_support import check as support_check
from next_pike_normal_acceptance_resume import combined
from next_publish import publish


def append_evidence(name):
    identity, parameter, lane = paths(name)
    destination = R / "benchmarks/ngcc-opt-aarch64/evidence" / evidence_folder(name)
    with (H.parent / "main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        manifest = json.loads((destination / "manifest.json").read_text())
        origins = json.loads((destination / "artifact-origins.json").read_text())
        additions = {}
        for side in ("candidate", "current", "parent", "main"):
            record_path = lane / ("api-" + side + "-bound.json")
            api = json.loads(record_path.read_text())
            result = Path(api["isolated_ciphertext_mutation_evidence"]["result_path"])
            work = result.parent
            expected = json.loads((work / "manifest.json").read_text())
            assert all(sha(work / rel) == digest for rel, digest in expected.items())
            for source in work.rglob("*"):
                if source.is_file():
                    rel = "isolated-mutations/" + side + "/" + str(source.relative_to(work))
                    additions[rel] = source.read_bytes()
            for suffix in (".json", ".log", ".exit.json", ".command.json"):
                source = lane / ("api-normal-" + side + "-bound" + suffix)
                additions["isolated-mutations/" + side + "/normal-replay" + suffix] = source.read_bytes()
        readme = (destination / "README.md").read_text()
        note = (
            "\n异常密文验证采用独立子进程。每个实现与参考实现对照 18 组输入，"
            "比较完整返回结果及随机数状态，或比较原生断言。参考实现触发的断言"
            "在优化实现中仍可观察；这项验证证明所测输入的行为一致性。"
            "异常密文拒绝能力与健壮性尚未确立。完整输入、输出和退出记录"
            "保存在 `isolated-mutations/`。\n")
        additions["README.md"] = (readme + note).encode()
        for rel, data in additions.items():
            digest = hashlib.sha256(data).hexdigest()
            origins[rel] = dict(sha256=digest, generated_or_refreshed_by=str(Path(__file__)))
            path = destination / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            if rel != "README.md":
                assert not path.exists()
            path.write_bytes(data)
            manifest[rel] = digest
        origin_bytes = (json.dumps(origins, indent=2) + "\n").encode()
        (destination / "artifact-origins.json").write_bytes(origin_bytes)
        manifest["artifact-origins.json"] = hashlib.sha256(origin_bytes).hexdigest()
        save(destination / "manifest.json", manifest)
        assert all(sha(destination / rel) == digest for rel, digest in manifest.items())
    save(lane / "normal-recovery-publication.json", dict(
        status="PASS", evidence=str(destination), native_reference_assertions_disclosed=True,
        isolated_raw_evidence_archived=True))


def main(name):
    lane = paths(name)[2]
    support_check(lane)
    assert json.loads((lane / "normal-recovery-validation.json").read_text())["status"] == "PASS"
    decision = json.loads((lane / "timing-review.json").read_text())["decision"]
    if decision == "PROMOTE":
        publish(name)
        candidate(name, main=True)
        combined(name, "main", True)
        run(lane, "main-receipt", [PY, "-B", H / "next_main_receipt.py", name])
        run(lane, "prior-raw-preservation", [PY, "-B", H / "next_previous_evidence.py", name])
        append_evidence(name)
    else:
        save(lane / "normal-recovery-publication.json", dict(status="PASS", decision="HOLD",
            main_unchanged=True, original_failed_receipts_preserved=True))
    print("PIKE RECOVERY PUBLICATION FINISHED", name, decision, flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
