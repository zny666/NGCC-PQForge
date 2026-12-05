"""Reconstruct the candidate overlay in a disposable cache project."""
from pathlib import Path
import shutil
import lane

L = lane.LANE
target = L / "patch-reconstruction"
number = 1
while target.exists():
    target = L / ("patch-reconstruction-" + str(number))
    number += 1
relative = Path("vendor/ngcc-opt-aarch64/hash-33")
shutil.copytree(L / "installed/project" / relative, target / relative)
lane.run("patch-reconstruction-check", ["git", "apply", "--check", L / "promotion.patch"], target)
lane.run("patch-reconstruction-apply", ["git", "apply", L / "promotion.patch"], target)
expected = L / "candidate/project" / relative
actual = target / relative
left = {str(p.relative_to(expected)): lane.sha(p) for p in expected.rglob("*") if p.is_file()}
right = {str(p.relative_to(actual)): lane.sha(p) for p in actual.rglob("*") if p.is_file()}
assert left == right
lane.write(L / "patch-reconstruction.json", {"status": "PASS", "files": left,
    "applied_only_in": str(target), "main_untouched": True})
print("PASS: isolated patch reconstruction equals candidate overlay bytes.")
