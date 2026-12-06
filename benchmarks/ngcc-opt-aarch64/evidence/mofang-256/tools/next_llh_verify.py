"""LLH32 native budget, integer permutation/API, KAT, ABI and replay."""
import ctypes as CT
import json
import random
import sys
from next_pair import H,C,R,PY,paths,libraries,run,save,sha
from next_llh_model import permutation,digest,RC,RC64,MASK
from next_mofang_verify import target,kat
sys.path.insert(0,str(H.parent/"breadth-r03"))
from parent_hash_api import API,Guard
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import checksum
def verify(name,side,bound):
    identity,parameter,lane=paths(name)
    width=32 if name=="llh256" else 64
    word=CT.c_uint32 if width==32 else CT.c_uint64
    mask=(1<<width)-1
    constants_values=RC if width==32 else RC64
    apis=[API(str(p)) for p in (libraries(name)[0],target(name,side))]
    kernel=getattr(apis[1].lib,"pqf_llh"+str(width))
    kernel.argtypes,kernel.restype=[CT.c_void_p,CT.c_void_p,CT.c_uint],None
    constants=(word*len(constants_values))(*constants_values)
    rng=random.Random(0x1632)
    perms=[]
    for case in range(160):
        state=[rng.getrandbits(width) for _ in range(24)]
        if case<24: state=[mask if i==case else 0 for i in range(24)]
        for rounds in (0,1,2,len(constants_values)-1,len(constants_values)):
            expected=permutation(state,rounds,width)
            s=(word*32)(*([mask]*4),*state,*([mask]*4))
            kernel(CT.byref(s,4*CT.sizeof(word)),constants,rounds)
            assert list(s)[4:28]==expected,(case,rounds)
            assert list(s)[:4]==list(s)[28:]==[mask]*4
            assert list(constants)==list(constants_values)
            perms.append(dict(state=state,rounds=rounds,output=expected))
    lengths=sorted(set(range(17))|{n*width*8+d for n in (1,2,3,4) for d in (-8,-7,-2,-1,0,1,2,7,8)}|{448,8191,8192,65536})
    records=[]
    for case,bits in enumerate(lengths):
        message=bytes((i*37+case*19+bits)&255 for i in range(max(1,(bits+7)//8)))
        expected=digest(message,bits,width)
        observed=[api.call(message,bits,width*8,case%16) for api in apis]
        assert observed[0]==observed[1],bits
        assert observed[0][0]==0 and observed[0][1]==expected+b"\xa5"*(256-width)
        records.append(dict(message=message.hex(),bits=bits,requested=width*8,output=expected.hex(),offset=case%16,post_random=observed[0][2].hex()))
    # Actual unsupported-length statuses must preserve the whole output.
    for requested in (0,1,7,width*8-1,width*8+1,width*16):
        observed=[api.call(b"\x80",1,requested,3) for api in apis]
        assert observed[0]==observed[1] and observed[0][0]==-1 and observed[0][1]==b"\xa5"*256
    message=bytes(range(56)); altered=bytes([128])+message[1:]
    expected=digest(message,448,width); changed=digest(altered,448,width)
    assert expected!=changed
    formal=[]
    for case in range(30):
        seed=bytes((j+(case >> ((j%8)*8)))&255 for j in range(48))
        results=[]
        for api in apis:
            seeded=Guard(48,seed)
            assert api.lib.ngcc_seed(seeded.pointer,48)==0
            context=(CT.c_ubyte*165).in_dll(api.lib,"drng_algorithm")
            before=bytes(context)
            for data,want in ((message,expected),(message,expected),(altered,changed)):
                source=Guard(56,data,case%16); out=Guard(width,offset=case%16)
                assert api.lib.CryptHash(width*8,source.pointer,448,out.pointer)==0
                assert out.bytes()==want and source.bytes()==data and bytes(context)==before and seeded.bytes()==seed
            results.append(before)
        assert results[0]==results[1]
        formal.append(dict(seed=seed.hex(),message=message.hex(),checksum_message=altered.hex(),digest=expected.hex(),
            drng=results[0].hex(),public_case_fnv1a64=checksum((altered,expected))))
    raw={}
    if bound:
        for p in lane.glob("formal-*.json"):
            if ".command." in p.name or ".exit." in p.name: continue
            assert json.loads(p.read_text())["public_case_fnv1a64"]==[r["public_case_fnv1a64"] for r in formal]
            raw[str(p)]=sha(p)
        assert len(raw)==6
    result=dict(status="PASS",paired_exact_checks=len(records)+36,integer_checks=len(records)*2+len(perms),
        permutation_cases=len(perms),permutation_records=perms,integer_records=records,formal_full_records=formal,
        all90_checksums_per_side_reconstructed=bound,raw_sha256=raw,
        libraries=[dict(path=str(api.path),sha256=sha(api.path)) for api in apis],
        scope=f"Independent integer LLH{width} nonlinear/mixing/rotations/constants and bit padding/feedforward; zero/intermediate/full rounds, full API, guards, DRNG165 and runner checksums.",
        limitations="Valid bounded input allocations; unsupported lengths tested; no failure injection; no official-vector claim.")
    save(lane/("api-"+side+("-bound" if bound else "")+".json"),result)
    print(json.dumps(dict(name=name,side=side,status="PASS",paired=result["paired_exact_checks"],integer=result["integer_checks"])),flush=True)
def abi(name,side):
    _,_,lane=paths(name)
    kernel=CT.CDLL(str(target(name,side)))
    fn=CT.CDLL(str(lane/"abi.dylib")).pqf_check_abi
    fn.argtypes,fn.restype=[CT.c_void_p]*9,CT.c_int
    width=32 if name=="llh256" else 64
    word=CT.c_uint32 if width==32 else CT.c_uint64
    constants=RC if width==32 else RC64
    state=(word*24)(*range(24)); rc=(word*len(constants))(*constants)
    assert fn(getattr(kernel,"pqf_llh"+str(width)),state,rc,CT.c_void_p(len(constants)),*([None]*5))==0
    print("PASS callee-saved GPR/SIMD and stack",flush=True)
def check(name,side="candidate",bound=True):
    _,_,lane=paths(name)
    run(lane,"api-"+side+("-bound" if bound else ""),[PY,"-B",H.parent/"run_four_native.py",PY,"-B",__file__,"verify",name,side,str(int(bound))])
    if not (lane/("abi-"+side+".exit.json")).exists():
        run(lane,"abi-"+side,[PY,"-B",H.parent/"run_four_native.py",PY,"-B",__file__,"abi",name,side])
def prepare(name):
    _,_,lane=paths(name)
    base=lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-16"
    parameter=paths(name)[1]
    source=base/parameter/"hash.c"
    oracle='#include "'+str(source)+'"\n'+r'''
#include <assert.h>
#include <stdio.h>
int main(void){
 uint64_t seed=0x1632; word_t state[32],want[24];
 for(unsigned c=0;c<1024;c++){
  unsigned rounds=c%(NR_DEFAULT+1);
  for(unsigned i=0;i<32;i++)state[i]=(word_t)-1;
  for(unsigned i=0;i<24;i++){
   seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;
   state[i+4]=want[i]=c<24?(i==c?(word_t)-1:0):(word_t)seed;
  }
  for(unsigned r=0;r<rounds;r++)llh_round(want,RC[r]);
  pqf_llh32(state+4,RC,rounds);
  assert(!memcmp(state+4,want,sizeof(want)));
  for(unsigned i=0;i<4;i++)assert(state[i]==(word_t)-1&&state[28+i]==(word_t)-1);
 }
 puts("PASS 1024 independent scalar LLH32 permutation cases and guards");
}
'''
    if name=="llh512": oracle=oracle.replace("pqf_llh32","pqf_llh64")
    (lane/"oracle.c").write_text(oracle)
    reference=R/"vendor/ngcc/hash-16/LLH/Implementations and Test_Vectors/LLH_C/API_CryptHash/Implementations/Reference_Implementation"/parameter
    for suffix,flags in (("",[]),("-sanitized",["-fsanitize=address,undefined","-fno-sanitize-recover=all"])):
        run(lane,"oracle"+suffix+"-compile",["clang","-O2","-std=gnu11","-march=armv8.4-a+crypto+sha3","-I"+str(reference),
            *flags,lane/"oracle.c",base/"asm/llh.S","-o",lane/("oracle"+suffix)])
        run(lane,"oracle"+suffix,[lane/("oracle"+suffix)])
    run(lane,"abi-compile",["clang","-dynamiclib",C/"abi8.S","-o",lane/"abi.dylib"])
    api=R/"vendor/ngcc/api"
    run(lane,"kat-compile",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",lane/"ngcc_kat"])
    for side,lib in zip(("installed","candidate"),libraries(name)):
        folder=lane/("kat-"+side); folder.mkdir()
        run(lane,"kat-"+side,[lane/"ngcc_kat","--out-dir",folder,"--count","100","--timeout","0",lib],allowed=(0,2))
    kat(name); check(name,bound=False)
if __name__=="__main__":
    action,name,*rest=sys.argv[1:]
    if action=="prepare": prepare(name)
    elif action=="bound": check(name,rest[0] if rest else "candidate")
    elif action=="verify": verify(name,rest[0],bool(int(rest[1])))
    elif action=="abi": abi(name,rest[0])
