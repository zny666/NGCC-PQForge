"""Prepare, validate and publish Alpha leaf-word caching separately."""
import json
import os
import subprocess
import sys

phase,name=sys.argv[1:]
assert phase in ("build","validate","publish") and name in ("alpha160f","alpha160s","alpha256f","alpha256s","alpha384f","alpha384s","alpha512f","alpha512s")
if name=="alpha160f":
    os.environ["PQF_ALPHA160_ROUND"]="r59"
elif name=="alpha160s":
    os.environ["PQF_ALPHA_S_ROUND"]="r60"
elif name=="alpha256f":
    os.environ["PQF_ALPHA256_ROUND"]="r62"
elif name=="alpha256s":
    os.environ["PQF_ALPHA_S_ROUND"]="r63"
elif name=="alpha384f":
    os.environ["PQF_ALPHA384_ROUND"]="r68"
elif name=="alpha384s":
    os.environ["PQF_N48_S_ROUND"]="r69"
else:
    os.environ["PQF_ALPHA512_ROUND"]="r64" if name=="alpha512f" else "r65"
from next_pair import H,PY,paths,reference,candidate
from next_cedrus_verify import prepare
from next_publish import publish

_,_,lane=paths(name)
if phase=="build":
    subprocess.run([PY,"-B",H/"next_setup_alpha_cached_words.py",name],check=True)
    reference(name)
    candidate(name)
    candidate(name,current=True)
elif phase=="validate":
    assert (lane/"current/build/sign-04.build.json").exists()
    prepare(name)
    subprocess.run([PY,"-B",H/"next_cedrus_measure.py",name],check=True)
else:
    assert (lane/"workflow-sha256.json").exists()
    if json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE":
        publish(name)
        subprocess.run([PY,"-B",H/"next_cedrus_main.py",name],check=True)
print("ALPHA CACHED WORDS PHASE FINISHED",phase,name,flush=True)
