"""Run report integration against completed evidence with outputs confined to temp."""
import ast
import contextlib
import fcntl
import io
import json
from pathlib import Path
import tempfile
from next_pair import H, budget, save, sha

script = Path("/tmp/pqforge_progress.py")
tree = ast.parse(script.read_text(), filename=str(script))
with tempfile.TemporaryDirectory(prefix="sqisquare-report-preflight-") as folder:
    assigned = 0
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
                isinstance(target, ast.Name) and target.id == "OUT" for target in node.targets):
            node.value = ast.Call(func=ast.Name(id="Path", ctx=ast.Load()),
                                  args=[ast.Constant(value=folder)], keywords=[])
            assigned += 1
    assert assigned == 1
    ast.fix_missing_locations(tree)
    with budget.slot():
        with (H.parent / "main-publication.lock").open("a+b") as lease:
            fcntl.flock(lease, fcntl.LOCK_EX)
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(tree, str(script), "exec"),
                     {"__name__": "__main__", "__file__": str(script)})
    audit = json.loads((Path(folder) / "audit.json").read_text())
    assert audit["errors"] == [] and audit["unpaired"] == []
    assert audit["paired_parameters"] == audit["optimized_parameters"]
    assert audit["candidates"] == 119 and audit["parameters"] == 589
    save(H / "sqisquare-report-static-preflight.json", dict(
        status="PASS", report_sha256=sha(script),
        validator_sha256=sha(H / "next_sqisquare_report_evidence.py"),
        coordinator_sha256=sha(__file__), audit=audit,
        actual_report_unchanged=True,
        scope="Existing completed evidence; report generated only in a temporary directory."))
print("SQISQUARE REPORT INTEGRATION PREFLIGHT PASS", audit["paired_parameters"], flush=True)
