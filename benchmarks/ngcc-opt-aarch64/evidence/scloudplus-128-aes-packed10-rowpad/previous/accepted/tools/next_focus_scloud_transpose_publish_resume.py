"""Package installed transpose code without re-running draft creation imports."""
import sys
from types import ModuleType
import next_focus_scloud_fused as trial

trial.L = trial.C / "focus-scloud-transpose-r152"
trial.PARAMETERS = tuple(f"Scloudplus-{n}-{mode}-packed10"
                        for n in (128,512) for mode in ("AES","SHAKE","SM3"))
adapter = ModuleType("next_focus_scloud_transpose")
adapter.__file__ = str(trial.H / "next_focus_scloud_transpose.py")
adapter.trial = trial
sys.modules[adapter.__name__] = adapter

import next_focus_scloud_transpose_release_resume as coordinator
release = coordinator.release
original = release.package

def package(p, previous):
    stats = original(p, previous)
    d = release.R / "benchmarks/ngcc-opt-aarch64/evidence" / (p.lower() + "-pair-transpose")
    release.copy(__file__, d / "tools/next_focus_scloud_transpose_publish_resume.py")
    release.save(d / "manifest.json", {str(f.relative_to(d)):release.sha(f)
                 for f in d.rglob("*") if f.is_file() and f.name != "manifest.json"})
    release.verifier.validate(d)
    return stats

release.package = package

if __name__ == "__main__":
    release.publish()
