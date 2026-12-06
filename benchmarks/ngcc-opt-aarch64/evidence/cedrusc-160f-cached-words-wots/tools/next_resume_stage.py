"""Resume an explicitly stopped configuration without repeating sparse setup."""
import json
import shutil
import sys
from next_pair import paths, sha, save, reference, candidate

name=sys.argv[1]
identity,parameter,lane=paths(name)
assert name in ("phoenix384f","cedrus256f")
frozen=json.loads((lane/"frozen-inputs.json").read_text())
for rel,digest in frozen["sources"].items(): assert sha(lane/rel)==digest
assert not (lane/"configure.exit.json").exists()
archive=lane/"scheduler-interrupted"
archive.mkdir()
for filename in ("configure.command.json","configure.log"):
    p=lane/filename
    if p.exists(): shutil.move(p,archive/filename)
save(archive/"reason.json",dict(status="EXPLICITLY_STOPPED",
    reason="Four CMake parents filled the native slots while child feature/compiler probes requested additional slots. Resume with at most three concurrent CMake parents; native limit remains four.",
    frozen_sources_unchanged=True))
reference(name)
candidate(name)
candidate(name,current=True)
if name.startswith("phoenix"):
    from next_phoenix_verify import prepare
    prepare(name)
else:
    from next_cedrus_verify import prepare
    prepare(name)
print("RESUMED READY",name,flush=True)
