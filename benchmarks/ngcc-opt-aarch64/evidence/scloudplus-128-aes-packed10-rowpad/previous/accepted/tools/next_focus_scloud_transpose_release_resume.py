"""Bind the confirmed transpose lane after legacy imports configure helpers."""
import sys
from types import SimpleNamespace
import next_focus_scloud_transpose_release as release

release.t.L = release.C / "focus-scloud-transpose-confirm-r162"
release.t.PARAMETERS = tuple(
    f"Scloudplus-{n}-{mode}-packed10"
    for n in (128,192,256,384,512) for mode in ("AES","SHAKE"))
release.g.final = SimpleNamespace(base=release.t, L=release.t.L,
                                 PARAMETERS=release.t.PARAMETERS)
release.g.G = release.C / "focus-scloud-transpose-release-gates-r168"

original_package = release.package

def package(p, previous):
    stats = original_package(p, previous)
    d = release.R / "benchmarks/ngcc-opt-aarch64/evidence" / (p.lower() + "-pair-transpose")
    release.copy(__file__, d / "tools/next_focus_scloud_transpose_release_resume.py")
    release.save(d / "manifest.json", {
        str(f.relative_to(d)): release.sha(f) for f in d.rglob("*")
        if f.is_file() and f.name != "manifest.json"})
    release.verifier.validate(d)
    return stats

release.package = package

if __name__ == "__main__":
    if sys.argv[1] == "gates":
        release.g.parent()
        release.g.finish()
    else:
        {"install": release.install, "publish": release.publish}[sys.argv[1]]()
