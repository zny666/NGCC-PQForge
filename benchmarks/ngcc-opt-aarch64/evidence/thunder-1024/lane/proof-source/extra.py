"""Additional correctness closure; native children use the existing budget."""
import lane

L = lane.LANE
api = L / "installed/project/vendor/ngcc/api"
source = (api / "ngcc_kat.c").read_text()
old = "hash_msg_partial(msg.p, bits, k == 2 ? seed : NULL);"
assert source.count(old) == 1
(L / "ngcc_kat_complete.c").write_text(source.replace(old, "hash_msg_full(msg.p, bits);"))
lane.run("complete-kat-compile", ["clang", "-O2", "-std=gnu11", "-fwrapv",
    "-fno-strict-aliasing", "-I" + str(api), L / "ngcc_kat_complete.c",
    api / "drng.c", "-o", L / "ngcc_kat_complete"])
prefix = L / "installed/prefix"
lane.run("wrapper-compile", ["clang", "-O2", "-I" + str(prefix / "include"),
    L / "wrapper.c", "-L" + str(prefix / "lib"), "-lpqforge",
    "-Wl,-rpath," + str(prefix / "lib"), "-o", L / "wrapper"])
for side in ("installed", "candidate"):
    lane.run("complete-kat-" + side, [L / "ngcc_kat_complete", "--out-dir",
        L / ("complete-kat-" + side), lane.library(side)], allowed=(0, 2))
    lane.run("wrapper-" + side, [L / "wrapper", lane.library(side)])
lane.run("wrapper-compare", ["cmp", L / "wrapper-installed.stdout", L / "wrapper-candidate.stdout"])
for stem in ("KAT_2_12_Thunder-1024.txt", "KAT_2_23_Thunder-1024.txt"):
    lane.run("complete-kat-compare-" + stem, ["cmp", L / "complete-kat-installed" / stem,
        L / "complete-kat-candidate" / stem])
lane.run("parent-api-state", [lane.PY, "-B", L / "parent_hash_api.py", "hash-33",
    lane.library("installed"), lane.library("candidate"), L / "parent-api-state.json"], native=True)
for name, cmd in (
    ("clang-version", ["clang", "--version"]),
    ("sdk-path", ["xcrun", "--show-sdk-path"]),
    ("sdk-version", ["xcrun", "--show-sdk-version"]),
    ("sdk-build", ["xcrun", "--show-sdk-build-version"]),
    ("system", ["sw_vers"]),
    ("architecture", ["uname", "-m"]),
    ("cmake-version", [lane.CMAKE, "--version"])):
    lane.run(name, cmd)
