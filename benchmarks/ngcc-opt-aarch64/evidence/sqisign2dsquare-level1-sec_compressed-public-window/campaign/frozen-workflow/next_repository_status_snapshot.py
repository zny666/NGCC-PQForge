"""Read a stable current table/evidence snapshot without rewriting deliverables."""
import ast
import collections
import fcntl
import json
from pathlib import Path
from next_pair import H, budget, save, sha

script = Path("/tmp/pqforge_progress.py")
tree = ast.parse(script.read_text())
nodes = []
for node in tree.body:
    if (isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)
        and isinstance(node.value.func, ast.Attribute)
        and isinstance(node.value.func.value, ast.Name)
        and node.value.func.value.id == "OUT" and node.value.func.attr == "mkdir"):
        break
    nodes.append(node)
else:
    raise AssertionError("report output boundary not found")
namespace = {"__name__": "read_only_status", "__file__": str(script)}
with budget.slot():
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        exec(compile(ast.Module(body=nodes, type_ignores=[]), str(script), "exec"), namespace)
        rows, candidates = namespace["rows"], namespace["candidates"]
        optimized = [r for r in rows if r["current_mean_us"] != ""]
        paired = [r for r in rows if r["mean_speedup"] != ""]
        summary = {
            "candidates": len(candidates), "parameters": len(rows),
            "optimized_candidates": sum(c["optimized_parameters"] > 0 for c in candidates),
            "optimized_parameters": len(optimized), "paired_parameters": len(paired),
            "gain_status": dict(collections.Counter(r["gain_status"] for r in optimized)),
            "speedup_over_2x_mean": sum(r["mean_speedup"] > 2 for r in paired),
            "speedup_over_2x_both": sum(min(r["mean_speedup"], r["median_speedup"]) > 2 for r in paired),
            "remaining_status": dict(collections.Counter(r["optimization_status"]
                for r in rows if r["current_mean_us"] == "")),
            "categories": {category: {
                "candidates": sum(c["category"] == category for c in candidates),
                "optimized_candidates": sum(c["category"] == category and c["optimized_parameters"] > 0
                    for c in candidates),
                "parameters": sum(r["category"] == category for r in rows),
                "optimized_parameters": sum(r["category"] == category for r in optimized),
                "gain_parameters": sum(r["category"] == category and
                    r["gain_status"] == "均值与中位数均降低≥1%" for r in optimized)}
                for category in ("kem", "sign", "hash", "kex")},
            "errors": namespace["errors"],
            "unpaired": [(r["candidate_id"], r["parameter"]) for r in optimized if r["mean_speedup"] == ""],
            "table_sha256": sha(namespace["ROOT"]/"benchmarks/ngcc-opt-aarch64/comparison.csv"),
            "report_rewritten": False,
            "scope": "Current table coverage and paired performance; table entries may still await actual-main completion."
        }
save(H/"repository-status-snapshot.json", summary)
print(json.dumps(summary, ensure_ascii=False, indent=2), flush=True)
