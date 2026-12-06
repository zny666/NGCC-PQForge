"""Full signature trial of a private lazy matrix stream, preserving public state APIs."""
import ctypes as CT
import json
import random
import shutil
import sys
from pathlib import Path
import next_focus_compass_sig_trial as original
from next_pair import H,R,C,budget,save,sha
from next_small_hash_trial import HashTrial
from next_guarded_region import EndRegion
from next_focus_compass_stream_screen import expected
T=HashTrial("sign-06",tuple(f"COMPASS-SIG-{n}" for n in (128,256,384,512)),
    C/"focus-compass-sig-stream-r147",original.T.runner_lane,__file__)
original.T=T
old_verify=original.verify

def setup():
    screen=json.loads((C/"focus-compass-sig-stream-screen-r146/screen.json").read_text())
    assert screen["status"]=="PASS" and screen["source_sha256"]==sha(H/"compass_sig_matrix_stream.h")
    T.lane.mkdir()
    for side in ("current","candidate"):
        root=T.lane/side/"project";root.mkdir(parents=True)
        for folder in ("tools","metadata"):
            shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        shutil.copytree(R/"vendor/ngcc-opt-aarch64/sign-06",root/"vendor/ngcc-opt-aarch64/sign-06")
    overlay=T.lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-06"
    text=(overlay/"poly_asm.c").read_text()
    text=text.replace('#include "poly_reference.inc"',
        '#undef poly_uniform\n#define poly_uniform pqf_compass_reference_uniform\n#include "poly_reference.inc"\n'
        '#undef poly_uniform\n#define poly_uniform COMPASS_SIG_NAMESPACE(poly_uniform)')
    source=(overlay/"poly_reference.inc").read_text()
    start=source.index("void poly_uniform(poly *a,")
    end=source.index("\n/*************************************************",start)
    uniform=source[start:end].replace("stream128_state state;","pqf_sig_matrix_stream state;")
    uniform=uniform.replace("stream128_init(&state, seed, nonce);","pqf_sig_matrix_init(&state, seed, nonce);")
    uniform=uniform.replace("stream128_squeezeblocks(buf, POLY_UNIFORM_NBLOCKS, &state);",
        "pqf_sig_matrix_squeeze(buf, POLY_UNIFORM_NBLOCKS*STREAM128_BLOCKBYTES, &state);")
    uniform=uniform.replace("stream128_squeezeblocks(buf + off, 1, &state);",
        "pqf_sig_matrix_squeeze(buf + off, STREAM128_BLOCKBYTES, &state);")
    assert "stream128_" not in uniform
    (overlay/"poly_stream_asm.c").write_text(text+'\n#include "matrix_stream.h"\n'+uniform)
    shutil.copy2(H/"compass_sig_matrix_stream.h",overlay/"matrix_stream.h")
    config=json.loads((overlay/"implementation.json").read_text())
    config["default"]["replace"]["poly.c"]="poly_stream_asm.c"
    save(overlay/"implementation.json",config)
    for name in ("timing-runner","runner-freeze.json"):
        shutil.copy2(T.runner_lane/name,T.lane/name)
    shutil.copy2(R/"benchmarks/ngcc-opt-aarch64/comparison.csv",T.lane/"previous-comparison.csv")
    helpers=(Path(__file__),H/"next_focus_compass_sig_trial.py",H/"next_pair.py",H/"next_small_hash_trial.py",
        H/"next_focus_compass_stream_screen.py",H/"compass_sig_matrix_stream.h",H/"next_guarded_region.py",
        H/"next_focus_compass_sig_screen.py",H.parent/"breadth-r06/parent_signature_api.py",
        H.parent/"breadth-r03/parent_kem_api.py")
    save(T.lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
        sources={str(p.relative_to(T.lane)):sha(p) for side in ("current","candidate") for p in (T.lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
        helpers={str(p):sha(p) for p in helpers},baseline_libraries={p:sha(T.module(p,"reference")) for p in T.parameters}))
    print("COMPASS SIG PRIVATE MATRIX STREAM FROZEN",flush=True)

def verify(p):
    level=int(p.split("-")[-1]);n=256 if level<=256 else 512
    q=2081281 if n==256 else 8380417;mask=0x1fffff if n==256 else 0x7fffff
    libs={s:CT.CDLL(str(T.module(p,s))) for s in ("reference","current","candidate")}
    fns={s:getattr(lib,f"pqcrystals_COMPASS_SIG{level}_ref_poly_uniform") for s,lib in libs.items()}
    for fn in fns.values():fn.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_uint16];fn.restype=None
    rng=random.Random(level+147);checks=0
    with budget.slot():
        for nonce in tuple(range(256))+(256,257,65535):
            seed=rng.randbytes(32);stream=expected(seed,nonce,4096)
            coeffs=[int.from_bytes(stream[i:i+3],"little")&mask for i in range(0,len(stream)-2,3)]
            coeffs=[v for v in coeffs if v<q][:n];assert len(coeffs)==n
            want=bytes((CT.c_int32*n)(*coeffs))
            for fn in fns.values():
                src,out=EndRegion(seed),EndRegion(bytes(n*4))
                try:
                    fn(out.pointer,src.pointer,nonce)
                    assert src.bytes()==seed and out.bytes()==want;checks+=1
                finally:src.close();out.close()
    save(T.lane/p/"matrix-sampler-oracle.json",dict(status="PASS",checks=checks,
        independent_hashlib_sm3=True,exact_page_bounds=True,nonces=259,
        module_sha256={s:sha(T.module(p,s)) for s in libs}))
    print("COMPASS SIG MATRIX SAMPLER ORACLE PASS",p,checks,flush=True)
    return old_verify(p)
original.verify=verify
if __name__=="__main__":
    {"setup":setup,"cohort":original.cohort}[sys.argv[1]]()
