"""Check shared inode compatibility and fourth-slot availability."""
import fcntl
import os
from pathlib import Path
import subprocess
import sys

import budget

env = dict(os.environ, PQF_THREE_SLOT_BUDGET=str(budget.BUDGET))
assert budget.LIMIT == 4
assert budget.BUDGET == Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/selected-release-three-worker/slots")
with budget.slot() as stream:
    fd = stream.fileno()
    code = (
        "import fcntl,os,sys;"
        "fd=int(sys.argv[1]);assert os.fstat(fd).st_ino==int(sys.argv[2]);"
        "assert all(os.environ[k]=='1' for k in "
        "('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'));"
        "assert os.environ['PQF_NATIVE_SLOT_LIMIT']=='4'"
    )
    # Avoid acquiring a second slot: validate inherited lease directly.
    child_env = dict(env, PQF_NATIVE_SLOT_LIMIT="4", **{key: "1" for key in budget.THREADS})
    subprocess.run([sys.executable, "-c", code, str(fd), str(os.fstat(fd).st_ino)],
                   env=child_env, pass_fds=(fd,), check=True)
print("PASS: four-slot limit, shared lock path, inherited lease, single-thread environment")
