import shutil
from lane import L, S, PY, run

history = L / "attempt-history/seal-1"
history.mkdir(parents=True)
for suffix in (".command.json", ".exit.json", ".stdout", ".stderr"):
    p = L / ("seal" + suffix)
    shutil.move(str(p), history / p.name)
run("seal", [PY, "-B", S / "run_four_native.py", PY, "-B", L / "seal.py"])
run("patch-check", ["git", "apply", "--check", L / "promotion.patch"], L / "installed/project")
run("verify", [PY, "-B", S / "run_four_native.py", PY, "-B", L / "verify.py"])
