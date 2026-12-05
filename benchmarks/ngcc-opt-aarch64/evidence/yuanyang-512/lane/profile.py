"""One bounded native call-stack profile; no process or log polling."""
import os
import subprocess
import time
from driver import L, budget, lib, run, save

argv = [str(L / "timing-runner"), "speed-cpu", str(lib("installed")),
        "1000", str(L / "profile-api-times.json"), "56"]
save(L / "profile-api.command.json", {"argv": argv, "cwd": str(L),
     "purpose": "hotspot discovery, excluded from formal samples", "threads": 1})
env = dict(os.environ)
env.update({key: "1" for key in budget.THREADS})
started = time.monotonic()
with budget.slot() as lease:
    with (L / "profile-api.stdout").open("xb") as out, (L / "profile-api.stderr").open("xb") as err:
        p = subprocess.Popen(argv, cwd=L, env=env, stdout=out, stderr=err, pass_fds=(lease.fileno(),))
        run(["sample", str(p.pid), "3", "5", "-mayDie", "-file", L / "hotspot.sample.txt"], "profile-sample")
        rc = p.wait()
save(L / "profile-api.exit.json", {"exit": rc, "elapsed_s": time.monotonic() - started})
assert rc == 0
