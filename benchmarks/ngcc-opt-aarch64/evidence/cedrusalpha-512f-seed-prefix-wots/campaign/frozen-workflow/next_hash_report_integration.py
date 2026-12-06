"""Prepare and test hash report dispatch; install only after the broad wave exits."""
import ast
import contextlib
import fcntl
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
from next_pair import H, budget, save, sha

SCRIPT = Path("/tmp/pqforge_progress.py")
ANCHOR = "sqisquare_spec.loader.exec_module(sqisquare_report)\n"
IMPORT = '''hash_spec = importlib.util.spec_from_file_location(
    "hash_direct_report_evidence",
    "/Users/bytedance/Library/Caches/pqforge-supervision/resume-optimization/next_hash_direct_report_evidence.py")
hash_report = importlib.util.module_from_spec(hash_spec)
hash_spec.loader.exec_module(hash_report)
'''
BRANCH_ANCHOR = "    # Original parent raw hashes are checked separately where supplied.\n"
BRANCH = '''    if d.get("workflow") == "hash-direct-blocks":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = hash_report.validate(p.parent)
            audit["hash_direct_release_packages"] += 1
            audit["hash_direct_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("Hash sealed release validation failed: " + str(p) + ": " + str(error))
            continue
'''


def proposed():
    source = SCRIPT.read_text()
    assert source.count(ANCHOR) == source.count(BRANCH_ANCHOR) == 1
    assert "hash_direct_report_evidence" not in source
    modified = source.replace(ANCHOR, ANCHOR+IMPORT).replace(BRANCH_ANCHOR, BRANCH+BRANCH_ANCHOR)
    ast.parse(modified)
    return source, modified


def preflight():
    assert (H/"continuous-supervision-wave-01/summary.json").exists(), "Await broad-wave exit before report preflight"
    source, modified = proposed()
    tree = ast.parse(modified, filename=str(SCRIPT))
    with tempfile.TemporaryDirectory(prefix="hash-report-preflight-") as folder:
        assignments = 0
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(target, ast.Name) and target.id == "OUT" for target in node.targets):
                node.value = ast.Call(func=ast.Name(id="Path", ctx=ast.Load()),
                                      args=[ast.Constant(value=folder)], keywords=[])
                assignments += 1
        assert assignments == 1
        ast.fix_missing_locations(tree)
        with budget.slot():
            with (H.parent/"main-publication.lock").open("a+b") as lease:
                fcntl.flock(lease, fcntl.LOCK_EX)
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(compile(tree, str(SCRIPT), "exec"),
                         {"__name__": "__main__", "__file__": str(SCRIPT)})
        audit = json.loads((Path(folder)/"audit.json").read_text())
        assert audit["errors"] == [] and audit["unpaired"] == [], audit
        assert audit["paired_parameters"] == audit["optimized_parameters"]
        assert audit["candidates"] == 119 and audit["parameters"] == 589
        save(H/"hash-report-integration-preflight.json", dict(status="PASS", audit=audit,
            original_sha256=hashlib.sha256(source.encode()).hexdigest(),
            proposed_sha256=hashlib.sha256(modified.encode()).hexdigest(),
            validator_sha256=sha(H/"next_hash_direct_report_evidence.py"),
            actual_report_unchanged=True))
    print("HASH REPORT PREFLIGHT PASS", audit["paired_parameters"], flush=True)


def install():
    assert (H/"continuous-supervision-wave-01/summary.json").exists()
    record = json.loads((H/"hash-report-integration-preflight.json").read_text())
    source, modified = proposed()
    assert record["status"] == "PASS"
    assert sha(SCRIPT) == record["original_sha256"]
    assert hashlib.sha256(modified.encode()).hexdigest() == record["proposed_sha256"]
    assert sha(H/"next_hash_direct_report_evidence.py") == record["validator_sha256"]
    SCRIPT.write_text(modified)
    print("HASH REPORT DISPATCH INSTALLED", flush=True)


if __name__ == "__main__":
    {"preflight": preflight, "install": install}[sys.argv[1]]()
