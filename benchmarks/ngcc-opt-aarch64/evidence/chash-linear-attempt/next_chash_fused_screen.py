"""C Hash column-constant fused tables and immutable round-constant screen."""
from next_pair import H,R,C,budget,run,save,sha
from next_guarded_region import EndRegion
import ctypes as CT
import re
import random
import json
import statistics

BASE=R/"vendor/ngcc-opt-aarch64/hash-03"
REF=R/"vendor/ngcc/hash-03/C Hash/Implementations/Reference_Implementation/CHash_512"
SBOX=(1,4,0,12,3,2,5,11,10,8,6,15,7,9,13,14)
COL=(12,9,0,8,11,2)


def constants():
    text=(REF/"CryptHash_AlgorithmInstance.c").read_text()
    chunk=text[text.index("RC_U32[28]"):text.index("/* 每行的列常量")]
    rc=[int(x,16) for x in re.findall(r"0x([0-9A-F]+)u",chunk)]
    assert len(rc)==28
    return bytes(v for c in rc for v in [*(c>>(28-4*k)&15 for k in range(8)),*([0]*8)])


def assembly():
    text=(BASE/"asm/permute.S").read_text()
    text=text.replace("ldr q24, [x2]","ldr q24, [x2]\n    adr x3, .Lfused_sboxes")
    start=text.index("    rowconst 0,1,2,3,12")
    end=text.index(".irp n,15,7,23,16",start)
    new=[]
    for row in range(6):
        new.append(f"    ldr q25, [x3, #{row*16}]")
        for reg in range(row*4,row*4+4):
            new.append(f"    tbl v{reg}.16b, {{v25.16b}}, v{reg}.16b")
    text=text[:start]+"\n".join(new)+"\n"+text[end:]
    text+="\n.p2align 4\n.Lfused_sboxes:\n"
    for col in COL:text+="    .byte "+",".join(str(SBOX[v^col]) for v in range(16))+"\n"
    return text


def glue():
    text=(BASE/"hash_asm.c").read_text()
    start=text.index("    uint8_t constants[28][16] = {{0}};")
    end=text.index("    pqf_chash_permute(s, &constants[0][0]);",start)
    c=constants()
    table="    static const uint8_t constants[28][16] = {\n"
    for i in range(28):table+="        {"+",".join(str(v) for v in c[i*16:(i+1)*16])+"},\n"
    return text[:start]+table+"    };\n"+text[end:]


MICRO=r'''
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <time.h>
#include <inttypes.h>
typedef void (*fn_t)(void *,const void *);
static uint64_t ns(clockid_t id){struct timespec t;clock_gettime(id,&t);return (uint64_t)t.tv_sec*1000000000+t.tv_nsec;}
int main(int argc,char **argv){
 if(argc!=4)return 2;
 void *a=dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),*b=dlopen(argv[2],RTLD_NOW|RTLD_LOCAL);
 fn_t f[2]={(fn_t)dlsym(a,"pqf_chash_permute"),(fn_t)dlsym(b,"pqf_chash_permute")};
 if(!f[0]||!f[1])return 3;
 uint8_t constants[448];FILE *file=fopen(argv[3],"rb");
 if(!file||fread(constants,1,448,file)!=448)return 4;fclose(file);
 puts("{\"records\":[");
 for(int batch=0;batch<90;batch++)for(int step=0;step<2;step++){
  int side=(batch+step)%2;uint8_t state[192];
  for(int i=0;i<192;i++)state[i]=(uint8_t)(i*37+batch);
  for(int i=0;i<64;i++)f[side](state,constants);
  uint64_t cpu=ns(CLOCK_PROCESS_CPUTIME_ID),wall=ns(CLOCK_MONOTONIC);
  for(int i=0;i<4096;i++)f[side](state,constants);
  uint64_t elapsed=ns(CLOCK_MONOTONIC)-wall,used=ns(CLOCK_PROCESS_CPUTIME_ID)-cpu,check=0;
  for(int i=0;i<192;i++)check=check*131+state[i];
  printf("%s{\"batch\":%d,\"side\":\"%s\",\"wall_ns\":%"PRIu64",\"cpu_ns\":%"PRIu64",\"checksum\":\"%016"PRIx64"\"}",
   batch||step?",\n":"",batch,side?"candidate":"current",elapsed,used,check);
 }
 puts("\n]}");return 0;
}
'''


def main():
    work=H/"chash-fused-screen-01";work.mkdir()
    (work/"compression.S").write_text(assembly());(work/"hash_asm.c").write_text(glue())
    (work/"constants.bin").write_bytes(constants())
    (work/"oracle.c").write_text('#include "CryptHash_AlgorithmInstance.c"\nvoid pqf_chash_reference(unsigned char *state){C_Engine1536_Perm28_plain(state);}\n')
    (work/"micro.c").write_text(MICRO)
    for tag,argv in (
        ("compile-current",["clang","-O2","-march=armv8.4-a+crypto+sha3","-dynamiclib",BASE/"asm/permute.S","-o",work/"current.dylib"]),
        ("compile-candidate",["clang","-O2","-march=armv8.4-a+crypto+sha3","-dynamiclib",work/"compression.S","-o",work/"candidate.dylib"]),
        ("compile-reference",["clang","-O2","-dynamiclib","-I"+str(REF),work/"oracle.c","-o",work/"oracle.dylib"]),
        ("compile-micro",["clang","-O2",work/"micro.c","-o",work/"runner"]),
        ("compile-abi",["clang","-O2","-dynamiclib",C/"abi8.S","-o",work/"abi.dylib"])):
        run(work,tag,argv)
    rng=random.Random(0x43484153);checks=0
    with budget.slot():
        ref=CT.CDLL(str(work/"oracle.dylib")).pqf_chash_reference
        ref.argtypes=[CT.c_void_p];ref.restype=None
        fns=[CT.CDLL(str(work/(side+".dylib"))).pqf_chash_permute for side in ("current","candidate")]
        for f in fns:f.argtypes=[CT.c_void_p]*2;f.restype=None
        rc=CT.create_string_buffer(constants())
        cases=[bytes(192),b"\xff"*192]+[rng.randbytes(192) for _ in range(100)]
        for bit in range(1536):
            case=bytearray(192);case[bit//8]=1<<(bit%8);cases.append(bytes(case))
        for index,data in enumerate(cases):
            out=CT.create_string_buffer(data);ref(out);expected=out.raw[:192]
            for f in fns:
                buffer=CT.create_string_buffer(b"\xa5"*3+data+b"\xa5"*3)
                f(CT.byref(buffer,3),rc)
                assert buffer.raw[:-1]==b"\xa5"*3+expected+b"\xa5"*3,index
                assert rc.raw[:-1]==constants()
                checks+=1
            if index%256==0:print("basis",index,flush=True)
        fn=fns[1];abi=CT.CDLL(str(work/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        for offset in range(16):
            data=rng.randbytes(192);expected=CT.create_string_buffer(data);ref(expected)
            state=CT.create_string_buffer(b"\xa5"*offset+data+b"\xa5"*16)
            assert abi(CT.cast(fn,CT.c_void_p),CT.byref(state,offset),rc,*([None]*6))==0
            assert state.raw[:-1]==b"\xa5"*offset+expected.raw[:192]+b"\xa5"*16;checks+=1
        state=EndRegion(bytes(192));rcpage=EndRegion(constants())
        try:
            expected=CT.create_string_buffer(bytes(192));ref(expected)
            fn(state.pointer,rcpage.pointer)
            assert state.bytes()==expected.raw[:192] and rcpage.bytes()==constants();checks+=1
        finally:state.close();rcpage.close()
    save(work/"correctness.json",dict(status="PASS",checks=checks,basis_bits=1536,assembly_sha256=sha(work/"compression.S")))
    run(work,"timing",[work/"runner",work/"current.dylib",work/"candidate.dylib",work/"constants.bin"])
    raw=json.loads((work/"timing.log").read_text())
    for batch in range(90):
        pair=[r for r in raw["records"] if r["batch"]==batch]
        assert len(pair)==2 and pair[0]["checksum"]==pair[1]["checksum"]
    stats={clock:{side:{metric:getter([r[clock]/4096 for r in raw["records"] if r["side"]==side])
                       for metric,getter in (("mean",statistics.mean),("median",statistics.median))}
                  for side in ("current","candidate")} for clock in ("wall_ns","cpu_ns")}
    gain={clock:{m:100*(1-stats[clock]["candidate"][m]/stats[clock]["current"][m])
                 for m in ("mean","median")} for clock in stats}
    save(work/"summary.json",dict(status="PASS",compression_only=True,stats=stats,reduction_percent=gain))
    print(json.dumps(gain),flush=True)


if __name__=="__main__":main()
