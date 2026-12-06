"""XRH-1 capacity-only feedback assembly, separate from rejected round kernels."""
import csv
import ctypes as CT
import fcntl
import json
from pathlib import Path
import re
import shutil
import sys
from next_pair import H, R, C, budget, save, sha
from next_zc_coverage import Coverage
from next_hash_trial_verify import prepare, kat
sys.path.insert(0,str(H.parent/"breadth-r04"))
from parent_xrh_oracle import permutation
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import checksum

PARAMETERS = tuple("XRH-1-"+str(n) for n in (512,768,1024))
TRIAL = Coverage("hash-28",PARAMETERS,C/"xrh1-capacity-r83",C/"feilian512-breadth-r23",__file__)


def assembly():
    lines = ["/* Save only feedback capacity; unchanged XRH1280 round body. */",
             "#ifdef __APPLE__", "#define F(n) _pqf_xrh1_feedback_##n",
             "#define PERM _XRH1280", "#else", "#define F(n) pqf_xrh1_feedback_##n",
             "#define PERM XRH1280", "#endif", ".text", ".p2align 4"]
    for bits in (512,768,1024):
        cap = (bits+64)//8
        offset = 160-cap
        save_area = (cap+15)//16*16
        frame = save_area+16
        lines += [f".globl F({bits})", f"F({bits}):",
                  f"sub sp, sp, #{frame}",f"stp x19, x30, [sp, #{save_area}]",
                  "mov x19, x0"]
        for i in range(0,cap-8,16):
            lines += [f"ldp x9, x10, [x19, #{offset+i}]",f"stp x9, x10, [sp, #{i}]"]
        if cap%16:
            lines += [f"ldr x9, [x19, #{offset+cap-8}]",f"str x9, [sp, #{cap-8}]"]
        lines += ["mov w0, #0","mov w1, #9","mov x2, x19","bl PERM"]
        for i in range(0,cap-8,16):
            lines += [f"ldp x9, x10, [x19, #{offset+i}]",f"ldp x11, x12, [sp, #{i}]",
                      "eor x9, x9, x11","eor x10, x10, x12",
                      f"stp x9, x10, [x19, #{offset+i}]"]
        if cap%16:
            lines += [f"ldr x9, [x19, #{offset+cap-8}]",f"ldr x10, [sp, #{cap-8}]",
                      "eor x9, x9, x10",f"str x9, [x19, #{offset+cap-8}]"]
        lines += ["mov w0, #9","mov w1, #18","mov x2, x19","bl PERM",
                  f"ldp x19, x30, [sp, #{save_area}]",f"add sp, sp, #{frame}","ret"]
    return "\n".join(lines)+"\n"


def setup():
    t=TRIAL
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        t.lane.mkdir()
        root=t.lane/"candidate/project"
        root.mkdir(parents=True)
        for folder in ("tools","metadata"):
            shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        overlay=root/"vendor/ngcc-opt-aarch64/hash-28"
        (overlay/"asm").mkdir(parents=True)
        (overlay/"asm/feedback.S").write_text(assembly())
        overrides={}
        for p in PARAMETERS:
            ref=R/"vendor/ngcc/hash-28/XRH-1/Implementations/Reference_Implementation"/p
            dest=overlay/"glue"/p
            dest.mkdir(parents=True)
            for header in ref.glob("*.h"):
                shutil.copy2(header,dest/header.name)
            text=(ref/"CryptHash_AlgorithmInstance.c").read_text()
            start=text.index("void XRH_edmc_permute")
            end=text.index("\nstatic void XRH_edmc_init",start)
            bits=int(p.split("-")[-1])
            new=f"""extern void pqf_xrh1_feedback_{bits}(uint64_t *);
void XRH_edmc_permute(uint64_t state[STATE_LANES]) {{
    pqf_xrh1_feedback_{bits}(state);
}}
"""
            (dest/"CryptHash_AlgorithmInstance.c").write_text(text[:start]+new+text[end:])
            overrides[p]={"replace":{"CryptHash_AlgorithmInstance.c":
                f"glue/{p}/CryptHash_AlgorithmInstance.c"}}
        save(overlay/"implementation.json",{
            "schema":1,"id":"hash-28","parameters":PARAMETERS,"assembly":["asm/feedback.S"],
            "overrides":overrides,"required_features":[],
            "description":"XRH-1 capacity-only AArch64 feedback save/XOR; submitted permutation, bit padding and squeeze bodies preserved."})
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        shutil.copy2(table,t.lane/"previous-comparison.csv")
        rows=[r for r in csv.DictReader(table.open()) if r["candidate_id"]=="hash-28"]
        assert not rows
        save(t.lane/"previous-table-rows.json",[])
        runner=json.loads((t.runner_lane/"runner-freeze.json").read_text())
        assert sha(t.runner_lane/"timing-runner")==runner["sha256"]
        assert sha(runner["core"])==runner["core_sha256"]
        shutil.copy2(t.runner_lane/"timing-runner",t.lane/"timing-runner")
        save(t.lane/"runner-freeze.json",runner)
        helpers=[Path(__file__),H/"next_zc_coverage.py",H/"next_pair.py",
                 H/"next_small_hash_trial.py",H.parent/"breadth-r04/parent_xrh_oracle.py"]
        save(t.lane/"frozen-inputs.json",{
            "identity":"hash-28","parameters":PARAMETERS,
            "current_control":"No assembly coverage; frozen current is exact reference.",
            "reference_receipt":sha(R/"vendor/ngcc/upstream.json"),
            "sources":{str(p.relative_to(t.lane)):sha(p) for p in root.rglob("*")
                       if p.is_file() and not p.is_symlink()},
            "baseline_libraries":{p:sha(t.module(p,"reference")) for p in PARAMETERS},
            "helpers":{str(p):sha(p) for p in helpers},"publication_pending":True})
        for p in helpers:
            shutil.copy2(p,t.lane/p.name)
    print("XRH CAPACITY STAGED",flush=True)


def integer_digest(message,bits,width,constants):
    rate=1280-width-64
    rb=rate//8
    state=bytes(160)
    def perm(data,first,last):
        words=[int.from_bytes(data[i:i+8],"little") for i in range(0,160,8)]
        return b"".join(w.to_bytes(8,"little") for w in permutation(words,first,last,constants))
    def absorb(data):
        transformed=perm(data,0,9)
        mixed=transformed[:rb]+bytes(a^b for a,b in zip(transformed[rb:],data[rb:]))
        return perm(mixed,9,18)
    blocks=bits//rate
    for n in range(blocks):
        data=message[n*rb:(n+1)*rb]+bytes(160-rb)
        state=absorb(bytes(a^b for a,b in zip(state,data)))
    remaining=bits-blocks*rate
    final=bytearray(state)
    tail=message[blocks*rb:]
    for i in range(remaining//8):
        final[i]^=tail[i]
    count=remaining%8
    if count:
        final[remaining//8]^=tail[remaining//8]&(255<<(8-count))
    final[remaining//8]^=128>>count
    state=absorb(bytes(final)) if remaining==rate-1 else bytes(final)
    final=bytearray(state)
    final[rb-1]^=1
    state=absorb(bytes(final))
    output=bytearray()
    while len(output)<width//8:
        output.extend(state[:min(rb,width//8-len(output))])
        if len(output)<width//8:
            state=perm(state,0,18)
    return bytes(output)


def verify(p,side):
    t=TRIAL
    width=int(p.split("-")[-1])
    rate=1280-width-64
    ref=R/"vendor/ngcc/hash-28/XRH-1/Implementations/Reference_Implementation"/p/"CryptHash_AlgorithmInstance.c"
    constants=[int(v,16) for v in re.findall(r"0x([0-9a-f]+)ULL",
        ref.read_text().split("const uint64_t ROUND_CONSTANTS[24] = {")[1].split("};")[0])]
    assert len(constants)==24
    from parent_hash_api import API
    records=[]
    with budget.slot():
        apis=[API(t.module(p,label)) for label in ("reference",side)]
        lengths=sorted(set(range(17))|{n*rate+d for n in (1,2,3)
                                     for d in (-8,-7,-1,0,1,7,8)}|{448,4096})
        for bits in lengths:
            message=bytes((i*37+bits)%256 for i in range(max(1,(bits+7)//8)))
            for outbits in (0,1,7,8,511,512,513,767,768,769,1023,1024,1025,2048):
                results=[api.call(message,bits,outbits,(bits+outbits)%8) for api in apis]
                assert results[0]==results[1],(p,bits,outbits)
                records.append({"bits":bits,"output_bits":outbits,"exact_equal":True})
        oracles=[]
        for bits in (0,1,7,8,448,rate-1,rate,rate+1,2*rate,2*rate+7):
            message=bytes((i*37+bits)%256 for i in range(max(1,(bits+7)//8)))
            expected=integer_digest(message,bits,width,constants)
            for api in apis:
                result,out,_=api.call(message,bits,width,3)
                assert result==0 and out==expected+bytes([0xA5])*(256-len(expected)),(p,bits)
            oracles.append({"bits":bits,"digest":expected.hex()})
        message=bytes(range(56))
        altered=bytes([128])+message[1:]
        expected=integer_digest(message,448,width,constants)
        changed=integer_digest(altered,448,width,constants)
        assert expected!=changed
        fingerprints=[]
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes,abi.restype=[CT.c_void_p]*9,CT.c_int
        for case in range(30):
            for api in apis:
                seed=(CT.c_ubyte*48)(*[((j+(case>>((j%8)*8)))&255) for j in range(48)])
                assert api.lib.ngcc_seed(seed,48)==0
                rng=(CT.c_ubyte*165).in_dll(api.lib,"drng_algorithm")
                before=bytes(rng)
                for data,target in ((message,expected),(message,expected),(altered,changed)):
                    source=(CT.c_ubyte*56).from_buffer_copy(data)
                    out=(CT.c_ubyte*256)(*([0xA5]*256))
                    assert api.lib.CryptHash(width,source,448,out)==0
                    assert bytes(out)==target+bytes([0xA5])*(256-len(target))
                    assert bytes(source)==data and bytes(rng)==before
                source=(CT.c_ubyte*56).from_buffer_copy(message)
                out=(CT.c_ubyte*256)(*([0xA5]*256))
                assert abi(CT.cast(api.lib.CryptHash,CT.c_void_p),CT.c_void_p(width),
                           source,CT.c_void_p(448),out,*([None]*4))==0
                assert bytes(out)==expected+bytes([0xA5])*(256-len(expected))
            fingerprints.append(checksum((altered,expected)))
    save(t.lane/p/("api-"+side+".json"),{
        "status":"PASS","records":records,"integer_records":oracles,
        "fingerprints":fingerprints,"api_abi":True,"drng_state_bytes":165,
        "scope":"Valid allocated inputs, bit/rate/squeeze boundaries, output guards, post-DRNG; integer full digests at ten boundaries.",
        "reference_source_sha256":sha(ref)})
    print("XRH CAPACITY API ORACLE ABI PASS",p,side,flush=True)
    return fingerprints


def cohort():
    t=TRIAL
    t.frozen()
    prepare(t)
    decisions={}
    for p in PARAMETERS:
        (t.lane/p).mkdir()
        t.build(p,"candidate")
        fingerprints=verify(p,"candidate")
        for side in ("reference","current","candidate"):
            kat(t,p,side)
        promote=t.timing(p,fingerprints)
        decisions[p]="PROMOTE" if promote else "HOLD"
        if promote:
            t.build(p,"parent")
            assert verify(p,"parent")==fingerprints
            kat(t,p,"parent")
        save(t.lane/p/"parameter-completed.json",{
            "status":"PASS","decision":decisions[p],"publication_pending":True})
    t.frozen()
    save(t.lane/"cohort-completed.json",{"status":"PASS","decisions":decisions,"publication_pending":True})
    print("XRH CAPACITY COHORT FINISHED",decisions,flush=True)


if __name__=="__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
