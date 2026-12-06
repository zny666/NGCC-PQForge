"""Independent clean-build confirmation of all ten pair-layout profiles."""
import json
import shutil
import sys
from pathlib import Path
import next_focus_scloud_transpose as adapter

t = adapter.trial
FIRST = t.L
SECOND = t.C / "focus-scloud-transpose-remaining-r157"
t.L = t.C / "focus-scloud-transpose-confirm-r161"
t.PARAMETERS = tuple(
    f"Scloudplus-{n}-{mode}-packed10"
    for n in (128, 192, 256, 384, 512) for mode in ("AES", "SHAKE"))

def setup():
    t.L.mkdir()
    for side in ("current", "candidate"):
        source = FIRST / side / "project"
        for p in t.PARAMETERS:
            old = FIRST if (FIRST / p).exists() else SECOND
            assert json.loads((old / p / "timing-review.json").read_text())["decision"] == "PROMOTE"
            assert t.sha(old / side / "project/vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c") == t.sha(source / "vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c")
        shutil.copytree(source, t.L / side / "project", symlinks=True)
    for name in ("timing-runner", "runner-freeze.json", "parent_kem_api.py", "previous-comparison.csv"):
        shutil.copy2(FIRST / name, t.L / name)
    t.save(t.L / "freeze.json", dict(
        parameters=t.PARAMETERS, helper_sha256=t.sha(t.__file__),
        adapter_sha256=t.sha(__file__),
        sources={str(f.relative_to(t.L)): t.sha(f)
                 for side in ("current", "candidate")
                 for f in (t.L / side / "project").rglob("*")
                 if f.is_file() and not f.is_symlink()},
        verifier_sha256=t.sha(t.L / "parent_kem_api.py")))

if __name__ == "__main__":
    setup()
    adapter.cohort()
