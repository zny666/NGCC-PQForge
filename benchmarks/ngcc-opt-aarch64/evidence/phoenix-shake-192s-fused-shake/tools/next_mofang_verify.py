"""Independent integer/API, generated KAT, guards, ABI and replay for DM."""
import ctypes as CT
import json
import random
import sys
from next_pair import H,C,R,PY,paths,libraries,run,save,sha
from next_mofang_model import dm,digest,RC,MASK
sys.path.insert(0,str(H.parent/"breadth-r03"))
from parent_hash_api import API,Guard
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import checksum

def target(name,side):
    identity,parameter,lane=paths(name)
    return libraries(name)[1] if side=="candidate" else lane/side/"build/modules"/identity/"lib"/f"lib{parameter}.so"

def verify(name,side,bound):
    identity,parameter,lane=paths(name)
    apis=[API(str(p)) for p in (libraries(name)[0],target(name,side))]
    rng=random.Random(0x19444d)
    kernel=apis[1].lib.pqf_mofang_dm
    kernel.argtypes,kernel.restype=[CT.c_void_p]*3,None
    constants=(CT.c_uint64*16)(*RC)
    permutations=[]
    for case in range(160):
        state=[rng.getrandbits(64) for _ in range(9)]
        keys=[rng.getrandbits(64) for _ in range(18)]
        if case<27:
            state=[MASK if i==case else 0 for i in range(9)]
            keys=[MASK if i+9==case else 0 for i in range(18)]
        expected=dm(state,keys)
        s=(CT.c_uint64*13)(MASK,MASK,*state,MASK,MASK)
        k=(CT.c_uint64*22)(MASK,MASK,*keys,MASK,MASK)
        kernel(CT.byref(s,16),CT.byref(k,16),constants)
        assert list(s)[2:11]==expected
        assert list(s)[:2]==list(s)[11:]==[MASK,MASK]
        assert list(k)==[MASK,MASK,*keys,MASK,MASK]
        permutations.append(dict(state=state,keys=keys,output=expected))
    lengths=sorted(set(range(17))|{n+d for n in (1152,2304,3456,4608) for d in (-8,-7,-2,-1,0,1,2,7,8)}|{448,8191,8192,65536})
    outputs=(0,1,7,8,255,256,257,511,512,513,767,768,769,2048) if name.endswith("xof") else (256 if name=="mofang256" else 512,)
    records=[]
    for case,bits in enumerate(lengths):
        message=bytes((i*37+case*19+bits)&255 for i in range(max(1,(bits+7)//8)))
        for requested in outputs:
            expected=digest(message,bits,parameter,requested)
            observed=[api.call(message,bits,requested,case%16) for api in apis]
            assert observed[0]==observed[1],(bits,requested)
            assert observed[0][0]==0 and observed[0][1]==expected+b"\xa5"*(256-len(expected))
            records.append(dict(message=message.hex(),bits=bits,requested=requested,output=expected.hex(),offset=case%16,post_random=observed[0][2].hex()))
    message=bytes(range(56)); altered=bytes([128])+message[1:]
    output_bits=256 if name!="mofang512" else 512
    expected=digest(message,448,parameter,output_bits)
    changed_expected=digest(altered,448,parameter,output_bits)
    assert expected!=changed_expected
    formal=[]
    for case in range(30):
        seed=bytes((j+(case >> ((j%8)*8)))&255 for j in range(48))
        results=[]
        for api in apis:
            seeded=Guard(48,seed)
            assert api.lib.ngcc_seed(seeded.pointer,48)==0
            context=(CT.c_ubyte*165).in_dll(api.lib,"drng_algorithm")
            before=bytes(context)
            for data,want in ((message,expected),(message,expected),(altered,changed_expected)):
                source=Guard(56,data,case%16); out=Guard(len(want),offset=case%16)
                assert api.lib.CryptHash(output_bits,source.pointer,448,out.pointer)==0
                assert out.bytes()==want and source.bytes()==data
                assert bytes(context)==before and seeded.bytes()==seed
            results.append(before)
        assert results[0]==results[1]
        formal.append(dict(seed=seed.hex(),message=message.hex(),checksum_message=altered.hex(),digest=expected.hex(),
                           drng=results[0].hex(),public_case_fnv1a64=checksum((altered,expected))))
    raw={}
    if bound:
        for p in lane.glob("formal-*.json"):
            if ".command." in p.name or ".exit." in p.name: continue
            assert json.loads(p.read_text())["public_case_fnv1a64"]==[f["public_case_fnv1a64"] for f in formal]
            raw[str(p)]=sha(p)
        assert len(raw)==6
    result=dict(status="PASS",paired_exact_checks=len(records)+30,integer_checks=len(records)*2+160,
        permutation_cases=160,permutation_records=permutations,integer_records=records,formal_full_records=formal,
        all90_checksums_per_side_reconstructed=bound,raw_sha256=raw,
        libraries=[dict(path=str(api.path),sha256=sha(api.path)) for api in apis],
        scope="Integer DM key schedules/S-box/mixing/rotations/feedforward and MDP padding; full outputs, unaligned offsets, guards, key immutability, DRNG165, runner checksum replay.",
        limitations="Valid bounded allocations and nonnegative XOF requests; no failure injection; generated KAT is not an official-vector claim.")
    save(lane/("api-"+side+("-bound" if bound else "")+".json"),result)
    print(json.dumps(dict(name=name,side=side,status="PASS",paired=result["paired_exact_checks"],integer=result["integer_checks"])),flush=True)

def abi(name,side):
    _,_,lane=paths(name)
    kernel=CT.CDLL(str(target(name,side)))
    fn=CT.CDLL(str(lane/"abi.dylib")).pqf_check_abi
    fn.argtypes,fn.restype=[CT.c_void_p]*9,CT.c_int
    state=(CT.c_uint64*9)(*range(9)); keys=(CT.c_uint64*18)(*range(18)); rc=(CT.c_uint64*16)(*RC)
    assert fn(kernel.pqf_mofang_dm,state,keys,rc,*([None]*5))==0
    print("PASS callee-saved GPR/SIMD and stack",flush=True)

def check(name,side="candidate",bound=True):
    _,_,lane=paths(name)
    run(lane,"api-"+side+("-bound" if bound else ""),[PY,"-B",H.parent/"run_four_native.py",PY,"-B",__file__,"verify",name,side,str(int(bound))])
    if not (lane/("abi-"+side+".exit.json")).exists():
        run(lane,"abi-"+side,[PY,"-B",H.parent/"run_four_native.py",PY,"-B",__file__,"abi",name,side])

def prepare(name):
    _,parameter,lane=paths(name)
    base=lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-19"
    oracle='#include "'+str(base/(parameter+".c"))+'"\n'+r'''
#include <assert.h>
int main(void){
 uint64_t seed=0x19444d, state[13],key[22],original[9],want[3][3],schedule[2][3][3];
 for(unsigned c=0;c<1024;c++){
  for(unsigned i=0;i<13;i++)state[i]=UINT64_MAX;
  for(unsigned i=0;i<22;i++)key[i]=UINT64_MAX;
  for(unsigned i=0;i<27;i++){
   seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;
   uint64_t value=c<27?(i==c?UINT64_MAX:0):seed;
   if(i<9)state[i+2]=original[i]=((uint64_t*)want)[i]=value;
   else key[i-7]=((uint64_t*)schedule)[i-9]=value;
  }
  encrypt1(want,schedule[0],schedule[1]);
  for(unsigned i=0;i<9;i++)((uint64_t*)want)[i]^=original[i];
  pqf_mofang_dm(state+2,key+2,ct);
  assert(!memcmp(state+2,want,72));
  assert(state[0]==UINT64_MAX&&state[1]==UINT64_MAX&&state[11]==UINT64_MAX&&state[12]==UINT64_MAX);
  assert(key[0]==UINT64_MAX&&key[1]==UINT64_MAX&&key[20]==UINT64_MAX&&key[21]==UINT64_MAX);
 }
 puts("PASS 1024 scalar-C versus mixed-register DM cases with sentinels");
}
'''
    (lane/"oracle.c").write_text(oracle)
    reference=R/"vendor/ngcc/hash-19/MoFang/Implementations/Reference_Implementation"/parameter
    for suffix,flags in (("",[]),("-sanitized",["-fsanitize=address,undefined","-fno-sanitize-recover=all"])):
        run(lane,"oracle"+suffix+"-compile",["clang","-O2","-std=gnu11","-march=armv8.4-a+crypto+sha3","-I"+str(reference),
            *flags,lane/"oracle.c",base/"asm/mofang.S","-o",lane/("oracle"+suffix)])
        run(lane,"oracle"+suffix,[lane/("oracle"+suffix)])
    run(lane,"abi-compile",["clang","-dynamiclib",C/"abi8.S","-o",lane/"abi.dylib"])
    api=R/"vendor/ngcc/api"
    run(lane,"kat-compile",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",lane/"ngcc_kat"])
    for side,lib in zip(("installed","candidate"),libraries(name)):
        folder=lane/("kat-"+side); folder.mkdir()
        run(lane,"kat-"+side,[lane/"ngcc_kat","--out-dir",folder,"--count","100","--timeout","0",lib],allowed=(0,2))
    kat(name)
    check(name,bound=False)

def kat(name):
    _,_,lane=paths(name)
    a,b=[sorted((lane/("kat-"+side)).glob("KAT_*.txt")) for side in ("installed","candidate")]
    assert len(a)==len(b)==2
    for p,q in zip(a,b): assert p.name==q.name and p.read_bytes()==q.read_bytes()
    save(lane/"kat-parity.json",dict(status="PASS",records_per_side=4100,full_file_equal=True,
        files={p.name:sha(p) for p in a},scope="4097 lengths 0..4096 bits plus three 2^23-bit message patterns; hash driver ignores --count",official_vectors_checked=False))

if __name__=="__main__":
    action,name,*rest=sys.argv[1:]
    if action=="prepare": prepare(name)
    elif action=="bound": check(name,rest[0] if rest else "candidate")
    elif action=="verify": verify(name,rest[0],bool(int(rest[1])))
    elif action=="abi": abi(name,rest[0])
