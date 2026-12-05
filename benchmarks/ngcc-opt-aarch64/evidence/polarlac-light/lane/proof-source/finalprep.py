from lane import L, S, PY, run, save
import json
import shutil

# The immutable one-argument probe checks the public in-place transforms.
prior = L.parent / "zcdm512-breadth-r05"
shutil.copy2(prior / "abi-probe.S", L / "abi-probe.S")
run("abi-compile", ["clang", "-O2", L / "abi.c", L / "abi-probe.S", "-o", L / "abi"])
from lane import lib
for side in ("installed", "candidate"):
    run("abi-" + side, [L / "abi", lib(side)])
index = []
for name in ("kat-compile", "oracle-compile", "oracle-compile-sanitized", "abi-compile"):
    cmd = json.loads((L / (name + ".command.json")).read_text())["argv"]
    i = cmd.index("-o")
    del cmd[i:i+2]
    cmd[1:1] = ["-M", "-MT", "proof"]
    tag = "dependency-" + name
    run(tag, cmd)
    index.append({"receipt": tag, "cwd": str(L)})
save(L / "dependency-index-tests.json", index)
origin = L.parent / "cedrusc-fors-c11-prefix-timing/runs/parent-c11-prefix-timing-01"
provenance = L / "runner-provenance"
provenance.mkdir()
for p in (origin / "harness").iterdir():
    if p.suffix in (".json", ".stdout", ".stderr", ".d"):
        shutil.copy2(p, provenance / p.name)
save(L / "runner-reuse.json", {"compiled_in_this_lane": False,
    "origin": str(origin), "compile_link_and_dependency_records": "runner-provenance",
    "formal_runner_fixed_before_testing": True,
    "source_and_binary_binding": "preparation.json"})
run("seal", [PY, "-B", S / "run_four_native.py", PY, "-B", L / "seal.py"])
run("patch-check", ["git", "apply", "--check", L / "promotion.patch"], L / "installed/project")
run("verify", [PY, "-B", S / "run_four_native.py", PY, "-B", L / "verify.py"])
