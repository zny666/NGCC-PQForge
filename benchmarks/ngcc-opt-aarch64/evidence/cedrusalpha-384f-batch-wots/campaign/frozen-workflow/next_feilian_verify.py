"""FEILIAN independent model, complete API, generated KAT, ABI and replay."""
import ctypes as CT
import json
import random
import sys
from next_pair import H,C,R,PY,paths,libraries,run,save,sha
from next_feilian_model import permutation,digest,RC,MASK
from next_mofang_verify import target,kat
sys.path.insert(0,str(H.parent/"breadth-r03"))
from parent_hash_api import API,Guard
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import checksum
def verify(name,side,bound):
    identity,parameter,lane=paths(name)
    strength=int(name[7:]); size=strength//8
    apis=[API(str(p)) for p in (libraries(name)[0],target(name,side))]
    kernel=apis[1].lib.pqf_feilian
    kernel.argtypes,kernel.restype=[CT.c_void_p]*4,None
    rng=random.Random(0x1020)
    permutations=[]
    for case in range(160):
        state=[rng.getrandbits(64) for _ in range(16)]
        message=[rng.getrandbits(64) for _ in range(16)]
        flags=[strength,MASK if case%2 else 0,rng.getrandbits(64),rng.getrandbits(64)]
        constants=[RC[r:]+RC[:r] for r in range(4)]
        if case<32:
            state=[MASK if i==case else 0 for i in range(16)]
            message=[MASK if i+16==case else 0 for i in range(16)]
        expected=permutation(state,message,flags,constants)
        arrays=[(CT.c_uint64*(len(values)+4))(MASK,MASK,*values,MASK,MASK) for values in
                (state,message,flags,[x for row in constants for x in row])]
        before=[list(a) for a in arrays]
        kernel(*[CT.byref(a,16) for a in arrays])
        assert list(arrays[0])[2:18]==expected,case
        assert list(arrays[0])[:2]==list(arrays[0])[18:]==[MASK,MASK]
        assert [list(a) for a in arrays[1:]]==before[1:]
        permutations.append(dict(state=state,message=message,flags=flags,output=expected))
    lengths=sorted(set(range(17))|{n*1024+d for n in (1,2,3,4) for d in (-8,-7,-2,-1,0,1,2,7,8)}|{448,8191,8192,65536})
    records=[]
    for case,bits in enumerate(lengths):
        message=bytes((i*37+case*19+bits)&255 for i in range(max(1,(bits+7)//8)))
        full=digest(message,bits,strength)
        requests=range(1,strength+1) if bits in (0,448,1023,1024,1025) else (1,7,8,strength-1,strength)
        for requested in requests:
            expected=bytearray(full[:(requested+7)//8])
            if requested%8: expected[-1]&=(255<<(8-requested%8))&255
            observed=[api.call(message,bits,requested,case%16) for api in apis]
            assert observed[0]==observed[1],(bits,requested)
            assert observed[0][0]==0 and observed[0][1]==expected+b"\xa5"*(256-len(expected))
            records.append(dict(message=message.hex(),bits=bits,requested=requested,output=expected.hex(),offset=case%16,post_random=observed[0][2].hex()))
    for requested in (-1,0,strength+1,2048):
        observed=[api.call(b"\x80",1,requested,3) for api in apis]
        assert observed[0]==observed[1] and observed[0][0]==-1 and observed[0][1]==b"\xa5"*256
    for api in apis:
        out=Guard(size)
        assert api.lib.CryptHash(strength,None,0,out.pointer)==0 and out.bytes()==digest(b"",0,strength)
        assert api.lib.CryptHash(strength,None,1,out.pointer)==-1
        assert api.lib.CryptHash(strength,None,0,None)==-1
    message=bytes(range(56)); altered=bytes([128])+message[1:]
    expected=digest(message,448,strength); changed=digest(altered,448,strength)
    assert expected!=changed
    formal=[]
    for case in range(30):
        seed=bytes((j+(case >> ((j%8)*8)))&255 for j in range(48))
        results=[]
        for api in apis:
            seeded=Guard(48,seed)
            assert api.lib.ngcc_seed(seeded.pointer,48)==0
            context=(CT.c_ubyte*165).in_dll(api.lib,"drng_algorithm"); before=bytes(context)
            for data,want in ((message,expected),(message,expected),(altered,changed)):
                source=Guard(56,data,case%16); out=Guard(size,offset=case%16)
                assert api.lib.CryptHash(strength,source.pointer,448,out.pointer)==0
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
    result=dict(status="PASS",paired_exact_checks=len(records)+40,integer_checks=len(records)*2+160,
        permutation_cases=160,permutation_records=permutations,integer_records=records,formal_full_records=formal,
        all90_checksums_per_side_reconstructed=bound,raw_sha256=raw,
        libraries=[dict(path=str(api.path),sha256=sha(api.path)) for api in apis],
        scope="Independent integer FEILIAN rounds, counters, flags, feedforward, full API truncation/masking; guards, input immutability, DRNG165 and checksum replay.",
        limitations="Bounded valid allocations; NULL/status checks included; no allocator failure injection or official-vector claim. Existing unused message bits are preserved.")
    save(lane/("api-"+side+("-bound" if bound else "")+".json"),result)
    print(json.dumps(dict(name=name,side=side,status="PASS",paired=result["paired_exact_checks"],integer=result["integer_checks"])),flush=True)
def abi(name,side):
    _,_,lane=paths(name)
    kernel=CT.CDLL(str(target(name,side)))
    fn=CT.CDLL(str(lane/"abi.dylib")).pqf_check_abi
    fn.argtypes,fn.restype=[CT.c_void_p]*9,CT.c_int
    state=(CT.c_uint64*16)(*range(16)); msg=(CT.c_uint64*16)(*range(16))
    flags=(CT.c_uint64*4)(int(name[7:]),MASK,0,448)
    rc=(CT.c_uint64*16)(*[RC[(i+i//4)%4] for i in range(16)])
    assert fn(kernel.pqf_feilian,state,msg,flags,rc,*([None]*4))==0
    print("PASS callee-saved GPR/SIMD and stack",flush=True)
def check(name,side="candidate",bound=True):
    _,_,lane=paths(name)
    run(lane,"api-"+side+("-bound" if bound else ""),[PY,"-B",H.parent/"run_four_native.py",PY,"-B",__file__,"verify",name,side,str(int(bound))])
    if not (lane/("abi-"+side+".exit.json")).exists():
        run(lane,"abi-"+side,[PY,"-B",H.parent/"run_four_native.py",PY,"-B",__file__,"abi",name,side])
def prepare(name):
    _,parameter,lane=paths(name)
    base=lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-10"
    oracle='#include "'+str(base/"glue"/parameter/"CryptHash_AlgorithmInstance.c")+'"\n'+r'''
#include <assert.h>
#include <stdio.h>
int main(void){
 uint64_t seed=0x1020, state[20], msg[20], flags[8], rc[4][4], want[4][4];
 for(unsigned c=0;c<1024;c++){
  for(unsigned i=0;i<20;i++)state[i]=msg[i]=UINT64_MAX;
  for(unsigned i=0;i<8;i++)flags[i]=UINT64_MAX;
  for(unsigned i=0;i<36;i++){
   seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;
   uint64_t value=c<32?(i==c?UINT64_MAX:0):seed;
   if(i<16)state[i+2]=((uint64_t*)want)[i]=value;
   else if(i<32)msg[i-14]=value;
   else flags[i-30]=value;
  }
  memcpy(rc[0],RC1,32);memcpy(rc[1],RC2,32);memcpy(rc[2],RC3,32);memcpy(rc[3],RC4,32);
  for(unsigned g=0;g<5;g++){
   const uint64_t *constants=rc[g%4];
   round_with_msg(want,msg+2,constants,flags+2);
   round_without_msg(want,constants,flags+2);
   round_without_msg(want,constants,flags+2);
   round_without_msg(want,constants,flags+2);
  }
  pqf_feilian(state+2,msg+2,flags+2,rc);
  assert(!memcmp(state+2,want,128));
  for(unsigned i=0;i<2;i++)assert(state[i]==UINT64_MAX&&state[18+i]==UINT64_MAX);
 }
 for(unsigned bits=0;bits<=4104;bits++){
  uint8_t msgbuf[514],a[HASH_BYTES],b[HASH_BYTES],*padded=NULL;size_t plen=0;
  for(unsigned j=0;j<sizeof(msgbuf);j++)msgbuf[j]=(uint8_t)(j*37+bits);
  size_t blocks=pad_message(msgbuf,bits,&padded,&plen);
  uint64_t state[4][4],next[4][4],words[16],counter[2];
  copy_state(state,FEILIAN_IV);
  for(size_t i=0;i<blocks;i++){
   load_block(padded+i*128,words);
   set_hash_bits(counter,i==blocks-1?bits:(i+1)*1024,0);
   feilian_compress(next,state,words,i==blocks-1,counter);
   copy_state(state,next);
  }
  free(padded);store_state(a,state);
  feilian_hash_internal(msgbuf,bits,b);
  assert(!memcmp(a,b,HASH_BYTES));
 }
 puts("PASS 1024 scalar permutation cases and 4105 original padding versus stack cases");
}
'''
    (lane/"oracle.c").write_text(oracle)
    reference=R/"vendor/ngcc/hash-10/FEILIAN/Implementations/Reference_Implementation"/parameter
    for suffix,flags in (("",[]),("-sanitized",["-fsanitize=address,undefined","-fno-sanitize-recover=all"])):
        run(lane,"oracle"+suffix+"-compile",["clang","-O2","-std=gnu11","-march=armv8.4-a+crypto+sha3","-I"+str(reference),
            *flags,lane/"oracle.c",base/"asm/permutation.S","-o",lane/("oracle"+suffix)])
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
