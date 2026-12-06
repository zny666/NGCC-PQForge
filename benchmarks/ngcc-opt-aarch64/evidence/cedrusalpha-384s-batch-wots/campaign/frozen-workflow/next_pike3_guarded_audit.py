"""Audit only the completed separate, corrected PIKE3 proof."""
import json
import sys
from next_pair import H, sha

assert sys.argv[1:] == ["3"]
dest = H / "pike3-field-guarded-draft"
proof = json.loads((dest / "field-model-verification.json").read_text())
record = json.loads((dest / "guarded-coordinator.json").read_text())
assert record["status"] == "PASS"
assert record["wrapper_sha256"] == proof["coordinator_sha256"] == sha(
    H / "next_pike3_guarded_model.py")
assert record["original_sha256"] == proof["original_coordinator_sha256"] == sha(
    H / "next_pike_field_draft_model.py")
assert record["generated_sha256"] == sha(dest / "guarded-model.py")
assert record["allocator_sha256"] == proof["guarded_allocator_sha256"] == sha(
    H / "next_guarded_region.py")
assert proof["guarded_allocator"] == "multi-page-end-region"
original = H / "next_pike_completed_field_audit.py"
text = original.read_text()
changes = {
    'dest = H / f"pike{level}-field-draft"':
        'dest = H / f"pike{level}-field-guarded-draft"',
    '("coordinator_sha256", H / "next_pike_field_draft_model.py"),':
        '("coordinator_sha256", H / "next_pike3_guarded_model.py"),',
}
for before, after in changes.items():
    assert text.count(before) == 1
    text = text.replace(before, after)
namespace = {"__name__": "guarded_audit"}
exec(compile(text, str(dest / "guarded-audit.py"), "exec"), namespace)
namespace["audit"](3)
(dest / "guarded-audit.py").write_text(text)
