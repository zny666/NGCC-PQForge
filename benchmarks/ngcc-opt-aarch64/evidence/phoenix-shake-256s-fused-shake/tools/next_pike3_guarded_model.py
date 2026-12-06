"""Separate PIKE3 proof with a scalable guard; preserve original coordinator."""
import sys
from next_pair import H, sha, save

assert sys.argv[1:] == ["3"]
original = H / "next_pike_field_draft_model.py"
text = original.read_text()
changes = {
    "from next_cedrus_partial_model import EndPage":
        "from next_guarded_region import EndRegion",
    'dest = H / f"pike{level}-field-draft"':
        'dest = H / f"pike{level}-field-guarded-draft"',
    "page = EndPage(bytes(array))": "page = EndRegion(bytes(array))",
    'coordinator_sha256=sha(H/"next_pike_field_draft_model.py"),':
        'coordinator_sha256=sha(H/"next_pike3_guarded_model.py"),\n'
        '        original_coordinator_sha256=sha(H/"next_pike_field_draft_model.py"),\n'
        '        guarded_allocator="multi-page-end-region",\n'
        '        guarded_allocator_sha256=sha(H/"next_guarded_region.py"),',
}
for before, after in changes.items():
    assert text.count(before) == 1
    text = text.replace(before, after)
dest = H / "pike3-field-guarded-draft"
assert not dest.exists()
# The original model creates its own output directory. Record exact executable
# coordinator and originals only after successful completion.
exec(compile(text, str(dest / "guarded-model.py"), "exec"),
     {"__name__": "__main__", "__file__": str(__file__)})
(dest / "guarded-model.py").write_text(text)
save(dest / "guarded-coordinator.json", dict(
    status="PASS", wrapper_sha256=sha(__file__),
    original_sha256=sha(original), generated_sha256=sha(dest / "guarded-model.py"),
    allocator_sha256=sha(H / "next_guarded_region.py")))
