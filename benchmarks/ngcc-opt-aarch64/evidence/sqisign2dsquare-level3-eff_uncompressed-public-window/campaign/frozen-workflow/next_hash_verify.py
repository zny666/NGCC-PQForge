"""XOF-specific independent model, exact replay, generated KAT and ABI."""
import ctypes as CT
import json
from pathlib import Path
import random
import sys
from next_pair import H, C, R, PY, paths, libraries, run, save, sha
from next_thunder_model import Model, MASK, rotate
sys.path.insert(0, str(H.parent / "breadth-r03"))
from parent_hash_api import API, Guard
sys.path.insert(0, str(H.parent / "breadth-r06"))
from parent_signature_api import checksum

def verify(name, side, bound=True):
    identity, parameter, lane = paths(name)
    target = libraries(name)[1] if side == "candidate" else lane / side / "build/modules" / identity / "lib" / f"lib{parameter}.so"
    apis = [API(str(p)) for p in (libraries(name)[0], target)]
    root = R / "vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation" / parameter
    model = Model(root / "CryptHash_AlgorithmInstance.c", root / "CryptHash_AlgorithmInstance.h")
    rng = random.Random(0x33584F46)
    permutations, records, formal = [], [], []
    for case in range(80):
        state = [rng.getrandbits(64) for _ in range(25)]
        if case < 25:
            state = [0]*25
            state[case] = MASK
        pho = [rotate(v,n) for v,n in zip(state,model.rot)]
        perm = model.permutation(state)
        for api in apis:
            for symbol, expected in (("pho_step", pho), ("permutation", perm)):
                fn = getattr(api.lib, symbol)
                fn.argtypes, fn.restype = [CT.POINTER(CT.c_uint64)], None
                raw = (CT.c_uint64*29)(MASK, MASK, *state, MASK, MASK)
                fn(CT.cast(CT.byref(raw,16), CT.POINTER(CT.c_uint64)))
                assert list(raw)[2:27] == expected
                assert list(raw)[:2] == list(raw)[27:] == [MASK,MASK]
        permutations.append(dict(input=state,pho=pho,permutation=perm))
    lengths = sorted(set(range(17)) | {center+d for center in (model.rate,2*model.rate,3*model.rate,4*model.rate)
        for d in (-8,-7,-2,-1,0,1,2,7,8)} | {448,8191,8192,65536})
    outputs = sorted({0,1,7,8,model.digest_bits-1,model.digest_bits,model.digest_bits+1,
        model.squeeze-1,model.squeeze,model.squeeze+1,2048})
    for case,bits in enumerate(lengths):
        message = bytes((i*37+case*19+bits)&255 for i in range(max(1,(bits+7)//8)))
        for requested in outputs:
            expected = model.digest(message,bits,requested)
            observed = [api.call(message,bits,requested,case%16) for api in apis]
            assert observed[0] == observed[1]
            assert observed[0][0] == 0 and observed[0][1][:len(expected)] == expected
            # API.call has a fixed 256-byte buffer; use only bounded requests here.
            assert observed[0][1][len(expected):] == b"\xa5"*(256-len(expected))
            records.append(dict(message=message.hex(),bits=bits,requested=requested,
                output=expected.hex(),offset=case%16,post_random=observed[0][2].hex()))
    message, altered = bytes(range(56)), bytes([128])+bytes(range(1,56))
    expected = model.digest(message,448,model.digest_bits)
    for case in range(30):
        seed = bytes((j+(case >> ((j%8)*8)))&255 for j in range(48))
        result = []
        for api in apis:
            seeded = Guard(48,seed)
            source, output = Guard(56,message,case%16), Guard(len(expected),offset=case%16)
            assert api.lib.ngcc_seed(seeded.pointer,48) == 0
            ctx = (CT.c_ubyte*165).in_dll(api.lib,"drng_algorithm")
            before = bytes(ctx)
            assert api.lib.CryptHash(model.digest_bits,source.pointer,448,output.pointer) == 0
            assert bytes(ctx) == before and source.bytes() == message and seeded.bytes() == seed
            # Reconstruct the runner's repeat and changed-message checks too.
            repeated = Guard(len(expected))
            assert api.lib.CryptHash(model.digest_bits,source.pointer,448,repeated.pointer) == 0
            assert repeated.bytes() == expected
            changed, changed_out = Guard(56,altered), Guard(len(expected))
            assert api.lib.CryptHash(model.digest_bits,changed.pointer,448,changed_out.pointer) == 0
            assert changed_out.bytes() == model.digest(altered,448,model.digest_bits) != expected
            assert bytes(ctx) == before
            result.append((output.bytes(),before))
        assert result[0] == result[1] and result[0][0] == expected
        formal.append(dict(seed=seed.hex(),message=message.hex(),checksum_message=altered.hex(),
            digest=expected.hex(),drng=result[0][1].hex(),public_case_fnv1a64=checksum((altered,expected))))
    raw_hashes = {}
    if bound:
        for p in lane.glob("formal-*.json"):
            if ".command." in p.name or ".exit." in p.name: continue
            assert json.loads(p.read_text())["public_case_fnv1a64"] == [v["public_case_fnv1a64"] for v in formal]
            raw_hashes[str(p)] = sha(p)
        assert len(raw_hashes) == 6
    report = dict(status="PASS",paired_exact_checks=len(records)+30,
        integer_checks=len(records)*2+320,permutation_cases=80,digest_cases=len(records),
        permutation_records=permutations,integer_records=records,formal_full_records=formal,
        all90_checksums_per_side_reconstructed=bound,raw_sha256=raw_hashes,
        libraries=[dict(path=str(a.path),sha256=sha(a.path)) for a in apis],
        scope="Independent arbitrary-precision permutation, bit padding, feed-forward and repeated squeezing; exact outputs, 32-byte guards, offsets, DRNG165 and runner replay.",
        limitations="Bounded valid nonnegative output requests; no NULL, huge length, allocation failure or short input injection.")
    save(lane / ("api-"+side+("-bound" if bound else "")+".json"), report)
    print(json.dumps(dict(name=name,side=side,status="PASS",paired=report["paired_exact_checks"],integer=report["integer_checks"])),flush=True)

def abi(name, side):
    identity,parameter,lane = paths(name)
    lib = libraries(name)[1] if side == "candidate" else lane / side / "build/modules" / identity / "lib" / f"lib{parameter}.so"
    kernel = CT.CDLL(str(lib))
    fn = CT.CDLL(str(lane / "abi.dylib")).pqf_check_abi
    fn.argtypes,fn.restype = [CT.c_void_p]*9, CT.c_int
    state = (CT.c_uint64*25)(*range(25))
    assert fn(kernel.pho_step,state,*([None]*7)) == 0
    print("PASS callee-saved GPR/SIMD registers and stack",flush=True)

def check(name,side="candidate",bound=True):
    _,_,lane = paths(name)
    run(lane,"api-"+side+("-bound" if bound else ""),[PY,"-B",H.parent/"run_four_native.py",PY,"-B",__file__,"verify",name,side,str(int(bound))])
    if not (lane / ("abi-"+side+".exit.json")).exists():
        run(lane,"abi-"+side,[PY,"-B",H.parent/"run_four_native.py",PY,"-B",__file__,"abi",name,side])
    assert json.loads((lane/("abi-"+side+".exit.json")).read_text())["exit"] == 0

def prepare(name):
    _,parameter,lane = paths(name)
    model_root = R / "vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation" / parameter
    model = Model(model_root/"CryptHash_AlgorithmInstance.c",model_root/"CryptHash_AlgorithmInstance.h")
    # requests must fit the shared API wrapper's 256-byte guarded buffer
    assert model.squeeze+1 <= 2048
    oracle = r'''
#include <stdint.h>
#include <stdio.h>
#include <assert.h>
extern void pho_step(uint64_t*);
static const unsigned r[25]={45,33,13,1,27,40,52,19,47,9,34,5,0,2,37,48,30,61,8,38,6,18,49,17,43};
static uint64_t rot(uint64_t x,unsigned n){return n ? (x>>n)|(x<<(64-n)):x;}
int main(void){
 uint64_t s=0x33584f46, a[29],e[25];
 for(unsigned c=0;c<1024;c++){
  for(unsigned i=0;i<29;i++)a[i]=UINT64_MAX;
  for(unsigned i=0;i<25;i++){
   s^=s<<13;s^=s>>7;s^=s<<17;
   a[2+i]= c<25 ? (i==c?UINT64_MAX:0):s;e[i]=rot(a[2+i],r[i]);
  }
  pho_step(a+2);
  for(unsigned i=0;i<25;i++)assert(a[2+i]==e[i]);
  assert(a[0]==UINT64_MAX&&a[1]==UINT64_MAX&&a[27]==UINT64_MAX&&a[28]==UINT64_MAX);
 }
 puts("PASS 1024 independent PHO rotations and boundary sentinels");
}
'''
    (lane/"oracle.c").write_text(oracle)
    asm = lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-33/asm/pho.S"
    for suffix,flags in (("",[]),("-sanitized",["-fsanitize=address,undefined","-fno-sanitize-recover=all"])):
        run(lane,"oracle"+suffix+"-compile",["clang","-O2","-std=gnu11",*flags,lane/"oracle.c",asm,"-o",lane/("oracle"+suffix)])
        run(lane,"oracle"+suffix,[lane/("oracle"+suffix)])
    run(lane,"abi-compile",["clang","-dynamiclib",C/"abi8.S","-o",lane/"abi.dylib"])
    api = R/"vendor/ngcc/api"
    run(lane,"kat-compile",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",lane/"ngcc_kat"])
    for side,lib in zip(("installed","candidate"),libraries(name)):
        folder = lane/("kat-"+side)
        folder.mkdir()
        run(lane,"kat-"+side,[lane/"ngcc_kat","--out-dir",folder,"--count","100","--timeout","0",lib],allowed=(0,2))
    kat_parity(name)
    check(name,bound=False)

def kat_parity(name):
    _,_,lane = paths(name)
    a,b = [sorted((lane/("kat-"+side)).glob("KAT_*.txt")) for side in ("installed","candidate")]
    assert len(a)==len(b)==2
    for p,q in zip(a,b):
        assert p.name == q.name and p.read_bytes() == q.read_bytes()
    save(lane/"kat-parity.json",dict(status="PASS",records_per_side=4100,full_file_equal=True,
        files={p.name:sha(p) for p in a},scope="4097 bit lengths 0..4096 plus three 2^23-bit message patterns; hash driver ignores --count.",
        official_vectors_checked=False))

if __name__ == "__main__":
    action,name,*rest = sys.argv[1:]
    if action == "prepare": prepare(name)
    elif action == "bound": check(name,rest[0] if rest else "candidate")
    elif action == "verify": verify(name,rest[0],bool(int(rest[1])))
    elif action == "abi": abi(name,rest[0])
    elif action == "finish": kat_parity(name); check(name,bound=False)
