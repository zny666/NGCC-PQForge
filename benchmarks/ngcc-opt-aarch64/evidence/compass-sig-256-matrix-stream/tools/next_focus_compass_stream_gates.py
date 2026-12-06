"""Fresh release coordinator; never writes to frozen matrix-stream trial inputs."""
import ctypes as CT
import fcntl
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path
import next_focus_compass_stream_trial as stream
from next_pair import H, R, C, budget, run, save, sha
from next_small_hash_trial import HashTrial
from next_hash_direct_acceptance_resume import dependencies
from next_guarded_region import EndRegion

sys.path.insert(0, str(R/"tools"))
import verify_compass_sig_stream_evidence as report
T = stream.T
L = T.lane
G = C/"focus-compass-sig-stream-gates-r149"
BASE = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202")
CLEAN = BASE.parent/"bundled-delivery-clean-20261202"


def module(p, side):
    if side in ("parent", "main"):
        return G/side/p/"build/modules/sign-06/lib"/("lib"+p+".so")
    return T.module(p, side)


def build(p, side, root):
    base = G/side/p
    receipt = base/"build/sign-06.build.json"
    if receipt.exists():
        rec = json.loads(receipt.read_text())
        assert rec["build_exit"] == 0 and rec["modules"][0]["sha256"] == sha(module(p, side))
        return
    sys.path.insert(0, str(root/"tools"))
    spec = importlib.util.spec_from_file_location("compass_stream_gate_"+side, root/"tools/arm_optimization.py")
    arm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arm)
    arm.subprocess.check_output = lambda argv, **kw: budget.run(argv, check=True, stdout=subprocess.PIPE, **kw).stdout
    arm.build("sign-06", [p], base/"work", base/"build", jobs=1)
    print("COMPASS STREAM CLEAN BUILD PASS", p, side, flush=True)


def verify(p, side):
    folder = G/("checks-"+side)
    work = folder/p
    work.mkdir(parents=True, exist_ok=True)
    receipt = work/"independent-api.json"
    if not receipt.exists():
        view = HashTrial("sign-06", T.parameters, folder, T.runner_lane, __file__)
        view.module = lambda parameter, label: module(parameter, side if label == "candidate" else label)
        stream.T = stream.original.T = view
        try:
            stream.verify(p)
        finally:
            stream.T = stream.original.T = T
    rec = json.loads(receipt.read_text())
    original = json.loads((L/p/"independent-api.json").read_text())
    assert rec["libraries"] == {label: sha(module(p, side if label == "candidate" else label)) for label in ("reference", "current", "candidate")}
    assert rec["records"] == original["records"] and rec["fingerprints"] == original["fingerprints"]
    abi_receipt = work/"sampler-abi.json"
    if not abi_receipt.exists():
        abi = CT.CDLL(str(G/"abi.dylib")).pqf_check_abi
        abi.argtypes = [CT.c_void_p]*9
        abi.restype = CT.c_int
        lib = CT.CDLL(str(module(p, side)))
        fn = getattr(lib, f"pqcrystals_COMPASS_SIG{p.split('-')[-1]}_ref_poly_uniform")
        n = 256 if p.endswith(("-128", "-256")) else 512
        seed, out = EndRegion(bytes(range(32))), EndRegion(bytes(n*4))
        try:
            with budget.slot():
                assert abi(CT.cast(fn, CT.c_void_p), out.pointer, seed.pointer, CT.c_void_p(65535), *([None]*5)) == 0
                assert seed.bytes() == bytes(range(32))
                expected = (CT.c_int32*n)()
                ref = getattr(CT.CDLL(str(module(p, "reference"))), f"pqcrystals_COMPASS_SIG{p.split('-')[-1]}_ref_poly_uniform")
                ref.argtypes = [CT.c_void_p, CT.c_void_p, CT.c_uint16]
                ref.restype = None
                ref(expected, seed.pointer, 65535)
                assert out.bytes() == bytes(expected)
        finally:
            seed.close()
            out.close()
        save(abi_receipt, dict(status="PASS", module_sha256=sha(module(p, side)), exact_page_bounds=True))
    assert json.loads(abi_receipt.read_text())["module_sha256"] == sha(module(p, side))
    return rec["fingerprints"]


def kat(p, side):
    work = G/p
    receipt = work/("kat-"+side+".json")
    if receipt.exists():
        rec = json.loads(receipt.read_text())
        assert rec["module_sha256"] == sha(module(p, side))
        return rec
    from benchmark_arm_optimization import kat_command
    out = work/("kat-"+side)
    out.mkdir()
    rec = kat_command(out/"recipe", "sign-06", p, module(p, side), G/"ngcc_kat", out)
    assert rec["status"] == "pass" and rec["exit_code"] == 0
    rec["module_sha256"] = sha(module(p, side))
    save(receipt, rec)
    print("COMPASS STREAM FULL KAT PASS", p, side, flush=True)
    return rec


def closure(p, side):
    if side == "reference":
        rec = json.loads((BASE/"ngcc-build/build.json").read_text())
        entry = next(r for r in rec["candidates"] if r["id"] == "sign-06")
        assert entry["build_exit"] == 0
        assert sha(CLEAN/"vendor/ngcc/sign-06/lib"/("lib"+p+".so")) == sha(module(p, side))
        lines = [s for s in Path(entry["log"]).read_text().splitlines() if "-Isrc/"+p+" " in s]
        return dependencies(G/p, "dependencies-reference", lines, CLEAN/"vendor/ngcc/sign-06")
    base = (G if side in ("parent", "main") else L)/side/p
    rec = json.loads((base/"build/sign-06.build.json").read_text())
    assert rec["build_exit"] == 0 and rec["modules"][0]["sha256"] == sha(module(p, side))
    for rel, value in rec["inputs_sha256"].items():
        assert sha(Path(rec["source_snapshot"])/rel) == value
    return dependencies(G/p, "dependencies-"+side, (base/"build/sign-06.build.log").read_text().splitlines(), base/"work/sign-06")


def normalized(values, root, snapshot):
    work = Path(snapshot).parents[2]/"work"
    result = {}
    for path, value in values.items():
        p = Path(path)
        for base, label in ((work, "WORK"), (R/"vendor/ngcc", "REFERENCE"), (root, "PROJECT"), (Path(snapshot), "SNAPSHOT")):
            if p.is_relative_to(base):
                key = label+"/"+str(p.relative_to(base))
                break
        else:
            key = str(p)
        assert key not in result or result[key] == value
        result[key] = value
    return result


def compare_builds(p, side):
    a = json.loads((L/"candidate"/p/"build/sign-06.build.json").read_text())
    b = json.loads((G/side/p/"build/sign-06.build.json").read_text())
    root = R if side == "main" else G/"parent/project"
    assert a["inputs_sha256"] == b["inputs_sha256"]
    for key in ("compile_flags", "cxxflags", "assembly_flags"):
        assert a[key].replace(str(L/"candidate/project"), "<PROJECT>") == b[key].replace(str(root), "<PROJECT>")
    ca = json.loads((G/p/"dependencies-candidate.json").read_text())
    cb = json.loads((G/p/("dependencies-"+side+".json")).read_text())
    assert normalized(ca, L/"candidate/project", a["source_snapshot"]) == normalized(cb, root, b["source_snapshot"])


def prepare():
    T.frozen()
    assert json.loads((L/"completed.json").read_text())["status"] == "PASS"
    G.mkdir(exist_ok=True)
    if not (G/"parent/project").exists():
        shutil.copytree(L/"candidate/project", G/"parent/project", symlinks=True)
    if not (G/"ngcc_kat").exists():
        shutil.copy2(L/"ngcc_kat", G/"ngcc_kat")
    if not (G/"abi.dylib").exists():
        run(G, "compile-abi", ["clang", "-O2", "-dynamiclib", C/"abi8.S", "-o", G/"abi.dylib"])
    save(G/"release-helper-freeze.json", {str(Path(__file__)): sha(__file__), str(R/"tools/verify_compass_sig_stream_evidence.py"): sha(R/"tools/verify_compass_sig_stream_evidence.py")})


def parent():
    prepare()
    for p in T.parameters:
        (G/p).mkdir(exist_ok=True)
        st, hashes, fp, decision = report.recompute(L/p, "sign-06", p)
        review = json.loads((L/p/"timing-review.json").read_text())
        assert decision == review["decision"] == "PROMOTE" and hashes == review["raw_sha256"]
        for clock in ("wall", "cpu"):
            for side in ("reference", "current", "candidate"):
                for metric in ("mean", "median"):
                    assert abs(st[clock][side]["end_to_end"][metric+"_us"]*1000-review["statistics"][clock]["statistics"][side][metric+"_ns"]) < 1e-8
        build(p, "parent", G/"parent/project")
        assert verify(p, "parent") == fp
        for side in ("reference", "current", "candidate", "parent"):
            closure(p, side)
        compare_builds(p, "parent")
        values = [kat(p, side)["generated_sha256"] for side in ("reference", "current", "candidate", "parent")]
        assert all(v == values[0] for v in values)
        save(G/p/"private-acceptance.json", dict(status="PASS", decision=decision, statistics=st,
             raw_sha256=hashes, fingerprints=fp, actual_main_verified=False))
        print("COMPASS STREAM SECOND BUILD ACCEPTED", p, flush=True)
    T.frozen()
    save(G/"parent-completed.json", dict(status="PASS", parameters=T.parameters))


def main():
    assert json.loads((G/"parent-completed.json").read_text())["status"] == "PASS"
    source = L/"candidate/project/vendor/ngcc-opt-aarch64/sign-06"
    control = L/"current/project/vendor/ngcc-opt-aarch64/sign-06"
    dest = R/"vendor/ngcc-opt-aarch64/sign-06"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        for file in control.rglob("*"):
            if file.is_file():
                assert sha(dest/file.relative_to(control)) == sha(file)
        for rel in ("poly_stream_asm.c", "matrix_stream.h", "implementation.json"):
            shutil.copy2(source/rel, dest/rel)
        try:
            for p in T.parameters:
                build(p, "main", R)
                st, hashes, fp, decision = report.recompute(L/p, "sign-06", p)
                assert verify(p, "main") == fp and decision == "PROMOTE"
                closure(p, "main")
                compare_builds(p, "main")
                values = [kat(p, s)["generated_sha256"] for s in report.SIDES]
                assert all(v == values[0] for v in values)
                acc = json.loads((G/p/"private-acceptance.json").read_text())
                acc.update(actual_main_verified=True, modules={s: sha(module(p, s)) for s in report.SIDES},
                           closures={s: json.loads((G/p/("dependencies-"+s+".json")).read_text()) for s in report.SIDES},
                           full_kat_sha256=values[0])
                save(G/p/"main-acceptance.json", acc)
                print("COMPASS STREAM ACTUAL MAIN VERIFIED", p, flush=True)
        except Exception:
            shutil.copy2(control/"implementation.json", dest/"implementation.json")
            save(G/"main-rollback.json", dict(status="RESTORED_PREDECESSOR_CONFIG"))
            raise
        save(G/"main-completed.json", dict(status="PASS", parameters=T.parameters))


if __name__ == "__main__":
    {"parent": parent, "main": main}[sys.argv[1]]()
