"""Keep the failed package and archive runner source plus the core receipt."""
import json
import shutil
from pathlib import Path
import next_focus_compass_publish as p
original=p.copy
def copy(source,dest):
    source=Path(source);dest=Path(dest)
    if source.suffix==".dylib":
        dest.parent.mkdir(parents=True,exist_ok=True)
        runner=json.loads((p.g.t.LANE/"runner-freeze.json").read_text())
        assert p.sha(source)==runner["core_sha256"]
        p.save(dest.with_suffix(".receipt.json"),dict(path=str(source),sha256=p.sha(source)))
        src=p.C/"feilian512-breadth-r23/installed/project/tools/ngcc_runner.c"
        assert p.sha(src)==runner["source_sha256"]
        original(src,dest.parent/"ngcc_runner.c")
    else:original(source,dest)
p.copy=copy
if __name__=="__main__":
    for parameter in p.g.t.PARAMETERS:
        dest=p.R/"benchmarks/ngcc-opt-aarch64/evidence"/(parameter.lower()+"-matrix4")
        if dest.exists() and not (dest/"manifest.json").exists():
            target=p.C/"focus-compass-package-failure-r128"/parameter
            target.parent.mkdir(exist_ok=True);assert not target.exists()
            shutil.move(str(dest),target)
    p.publish()
