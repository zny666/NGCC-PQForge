"""Eight quartic base blocks with exact scalar overlap fallback."""
import ast
import re
import shutil
import statistics
from next_pair import R,C,run,save,sha
import next_focus_polarlac_pointwise_screen as prior
L=C/"focus-polarlac-quartic-r209"
BASE=R/"vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-256"

def vector(text,scalar,name,mul):
    _,_,body=prior.function(text,scalar)
    body=re.sub(r"int\s+[^;]+;","",body)
    lines=[f"static void {name}(int16_t *r,const int16_t *a,const int16_t *b,int16x8_t zeta)","{"]
    for var in ("a","b"):
        lines.append(f"    int16x8x4_t {var}v=vld4q_s16({var});")
        for i in range(4):lines.append(f"    int16x8_t {var}{i}={var}v.val[{i}];")
    declared=set()
    for statement in body.split(";"):
        statement=statement.strip()
        if not statement:continue
        match=re.fullmatch(r"(\w+|r\[\d\])\s*(\+=|-=|=)\s*(.+)",statement,re.S)
        assert match,statement
        dest,op,rhs=match.groups();dest=dest.replace("[","").replace("]","")
        if op!="=":rhs=f"{dest} {'+' if op=='+=' else '-'} ({rhs})"
        expr=prior.expression(ast.parse(rhs,mode="eval").body,mul)
        prefix="int16x8_t " if dest not in declared else ""
        declared.add(dest);lines.append(f"    {prefix}{dest}={expr};")
    lines+=["    int16x8x4_t out;"]
    for i in range(4):lines.append(f"    out.val[{i}]=r{i};")
    lines+=["    vst4q_s16(r,out);","}"]
    return "\n".join(lines)+"\n"

def candidate(text):
    helpers=prior.HELPERS
    helpers=helpers.replace("return x != y && (x > y ? x-y : y-x)","return (x > y ? x-y : y-x)")
    helpers+=vector(text,"base_mul","pqf_quartic8","pqf_polar_mul")
    helpers+=vector(text,"con_basemul_769","pqf_conquartic8","pqf_polar_conmul")
    for public,scalar,vname,roots in (
        ("mq_poly_pointwise_mul","base_mul","pqf_quartic8","f"),
        ("con_poly_mul_ntt","con_basemul_769","pqf_conquartic8","con_ntt_f_769")):
        start,end,body=prior.function(text,public)
        const="const " if public.startswith("con_") else ""
        replacement=f'''void {public}(int16_t *r,{const}int16_t *a,{const}int16_t *b)
{{
    if (pqf_polar_partial(r,a)||pqf_polar_partial(r,b)) {{
{body}
        return;
    }}
    for(size_t off=0;off<RL_KEM_N;off+=32) {{
        int16_t roots[8];
        for(size_t j=0;j<8;j++) {{
            int16_t z={roots}[64+(off+4*j)/8];
            roots[j]=(j&1)?(int16_t)-z:z;
        }}
        {vname}(r+off,a+off,b+off,vld1q_s16(roots));
    }}
}}'''
        text=text[:start]+replacement+text[end:]
    forward='''#include <arm_neon.h>
#include <stddef.h>
static int pqf_polar_partial(const void *,const void *);
static void pqf_quartic8(int16_t *,const int16_t *,const int16_t *,int16x8_t);
static void pqf_conquartic8(int16_t *,const int16_t *,const int16_t *,int16x8_t);
'''
    return forward+text+helpers

TIMING=r'''
#include <time.h>
static double ns(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1e9+t.tv_nsec;}
static void timing(void) {
    int16_t a[512],b[512],out[512];
    for(unsigned j=0;j<512;j++){a[j]=(j*29)%513-256;b[j]=(j*17)%513-256;}
    for(unsigned kind=0;kind<2;kind++)for(unsigned batch=0;batch<90;batch++) {
        double times[2];
        for(unsigned order=0;order<2;order++) {
            unsigned side=(batch+order)%2;double begin=ns();
            for(unsigned j=0;j<1024;j++)
                (kind?(side?con_poly_mul_ntt:ref_con_poly_mul_ntt):(side?mq_poly_pointwise_mul:ref_mq_poly_pointwise_mul))(out,a,b);
            times[side]=(ns()-begin)/1024;
        }
        printf("RAW%u %.9f %.9f\n",kind,times[0],times[1]);
    }
}
'''

def main():
    L.mkdir()
    original=(BASE/"ntt.c").read_text()
    (L/"ntt.c").write_text(candidate(original))
    for name in ("params.h","ntt.h"):shutil.copy2(BASE/name,L/name)
    shutil.copy2(R/"vendor/ngcc-opt-aarch64/kem-30/asm/polarlac-256-whole.S",L/"whole.S")
    names=re.findall(r"^(?:void|int32_t|int)\s+(\w+)\(",original,re.M)
    (L/"reference.c").write_text("".join(f"#define {n} ref_{n}\n" for n in names)+original)
    # Original test keeps ample alias banks; only the actual page payload halves.
    test=prior.TEST.replace("edge?page-2048:0","edge?page-1024:0")
    test=test.replace("memcpy(p[j],input+j*1024,2048)","memcpy(p[j],input+j*1024,1024)")
    test=test.replace("memcmp(expected,p[0],2048)","memcmp(expected,p[0],1024)")
    test=test.replace("memcmp(p[1],input+1024,2048)","memcmp(p[1],input+1024,1024)")
    test=test.replace("memcmp(p[2],input+2048,2048)","memcmp(p[2],input+2048,1024)")
    test=test.replace("int main(void)","static void timing(void);\nint main(void)")
    test=test.replace('    printf("PASS %zu full-int16 model, alias and exact-page cases\\n",checks);',
                      '    printf("PASS %zu full-int16 model, alias and exact-page cases\\n",checks);\n    timing();')
    (L/"test.c").write_text(test+TIMING)
    raw=None
    for tag,extra in (("native",[]),("sanitized",["-fsanitize=address,undefined"])):
        run(L,"compile-"+tag,["clang","-O3","-fwrapv","-fno-strict-aliasing","-UNDEBUG",*extra,
            L/"ntt.c",L/"reference.c",L/"test.c",L/"whole.S","-o",L/tag])
        run(L,"test-"+tag,[L/tag])
        log=(L/("test-"+tag+".log")).read_text()
        assert "PASS 10240 full-int16 model, alias and exact-page cases" in log
        if tag=="native":
            raw={str(k):[tuple(map(float,line.split()[1:])) for line in log.splitlines() if line.startswith(f"RAW{k} ")] for k in (0,1)}
    assert all(len(v)==90 for v in raw.values())
    stats={k:{s:{m:f(row[i] for row in values) for m,f in (("mean_ns",statistics.mean),("median_ns",statistics.median))}
              for i,s in enumerate(("current","candidate"))} for k,values in raw.items()}
    gains={k:{m:100*(1-v["candidate"][m]/v["current"][m]) for m in v["current"]} for k,v in stats.items()}
    save(L/"screen.json",dict(status="PASS",model_cases=10240,all_overlap_fallback=True,
         exact_page_bounds=True,sanitizers=True,raw=raw,statistics=stats,reductions_percent=gains,
         current_sha256=sha(BASE/"ntt.c"),candidate_sha256=sha(L/"ntt.c"),
         helper_sha256=sha(__file__),full_kem_verified=False))
    save(L/"completed.json",dict(status="PASS"))
    print("POLAR QUARTIC SCREEN PASS",gains,flush=True)

if __name__=="__main__":
    main()
