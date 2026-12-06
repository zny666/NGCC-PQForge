"""Exact eight-block NEON pointwise multiplication, isolated screening."""
import ast
import ctypes as CT
import json
import re
import statistics
import time
from next_pair import R, C, budget, run, save, sha

L = C / "focus-polarlac-pointwise-r163"
REF = R / "vendor/ngcc/kem-30/Implementations/Reference_Implementation/x86"
PARAMETERS = ("POLARLAC-512", "POLARLAC-512-Star")

def function(text, name):
    match = re.search(r"(?:static\s+)?void\s+" + name + r"\s*\([^)]*\)\s*\{", text)
    assert match
    end, depth = match.end(), 1
    while depth:
        depth += (text[end] == "{") - (text[end] == "}")
        end += 1
    return match.start(), end, text[match.end():end-1]

def expression(node, mul):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Subscript):
        return node.value.id + str(node.slice.value)
    if isinstance(node, ast.BinOp):
        op = {ast.Add: "vaddq_s16", ast.Sub: "vsubq_s16"}[type(node.op)]
        return f"{op}({expression(node.left,mul)}, {expression(node.right,mul)})"
    if isinstance(node, ast.Call):
        assert node.func.id in ("fqmul", "con_fqmul_769") and len(node.args) == 2
        return f"{mul}({expression(node.args[0],mul)}, {expression(node.args[1],mul)})"
    raise AssertionError(ast.dump(node))

HELPERS = r'''
#include <arm_neon.h>
#include <stddef.h>
/* Lanes are independent eight-coefficient base blocks. Every arithmetic
 * conversion retains the scalar int16_t wrap and Montgomery representative. */
static inline int16x8_t pqf_polar_mulq(int16x8_t a, int16x8_t b, int16_t qi, int16_t q)
{
    int16x8_t u = vmulq_s16(vmulq_s16(a,b),vdupq_n_s16(qi));
    int32x4_t lo = vmlsl_s16(vmull_s16(vget_low_s16(a),vget_low_s16(b)),vget_low_s16(u),vdup_n_s16(q));
    int32x4_t hi = vmlsl_s16(vmull_high_s16(a,b),vget_high_s16(u),vdup_n_s16(q));
    return vcombine_s16(vshrn_n_s32(lo,16),vshrn_n_s32(hi,16));
}
static inline int16x8_t pqf_polar_mul(int16x8_t a, int16x8_t b)
{ return pqf_polar_mulq(a,b,QINV,RL_KEM_Q); }
static inline int16x8_t pqf_polar_conmul(int16x8_t a, int16x8_t b)
{ return pqf_polar_mulq(a,b,-767,CONJ_NTT_Q); }
static int pqf_polar_partial(const void *r, const void *a)
{
    uintptr_t x=(uintptr_t)r,y=(uintptr_t)a;
    return x != y && (x > y ? x-y : y-x) < RL_KEM_N*sizeof(int16_t);
}
'''

def vector_base(text, scalar, name, mul):
    _, _, body = function(text, scalar)
    body = re.sub(r"int16_t\s+[^;]+;", "", body)
    lines = [f"static void {name}(int16_t *r, const int16_t *a, const int16_t *b, int16x8_t zeta)", "{"]
    for var in ("a", "b"):
        lines += [f"    int16x8x4_t {var}lo=vld4q_s16({var}), {var}hi=vld4q_s16({var}+32);"]
        for i in range(4):
            lines += [f"    int16x8_t {var}{i}=vuzp1q_s16({var}lo.val[{i}],{var}hi.val[{i}]);",
                      f"    int16x8_t {var}{i+4}=vuzp2q_s16({var}lo.val[{i}],{var}hi.val[{i}]);"]
    declared = set()
    for statement in body.split(";"):
        statement = statement.strip()
        if not statement:
            continue
        m = re.fullmatch(r"(\w+|r\[\d\])\s*(\+=|=)\s*(.+)", statement, re.S)
        assert m, statement
        dest, op, rhs = m.groups()
        dest = dest.replace("[", "").replace("]", "")
        if op == "+=":
            rhs = f"{dest} + ({rhs})"
        value = expression(ast.parse(rhs, mode="eval").body, mul)
        prefix = "int16x8_t " if dest not in declared else ""
        declared.add(dest)
        lines.append(f"    {prefix}{dest} = {value};")
    lines += ["    int16x8x4_t lo,hi;"]
    for i in range(4):
        lines += [f"    lo.val[{i}]=vzip1q_s16(r{i},r{i+4}); hi.val[{i}]=vzip2q_s16(r{i},r{i+4});"]
    lines += ["    vst4q_s16(r,lo); vst4q_s16(r+32,hi);", "}"]
    return "\n".join(lines) + "\n"

def candidate(p):
    text = (REF / p / "ntt.c").read_text()
    helpers = HELPERS + vector_base(text, "base_mul", "pqf_polar_base8", "pqf_polar_mul")
    helpers += vector_base(text, "con_basemul_769", "pqf_polar_conbase8", "pqf_polar_conmul")
    text += helpers
    for public, scalar, vector, roots in (
        ("mq_poly_pointwise_mul", "base_mul", "pqf_polar_base8", "f"),
        ("con_poly_mul_ntt", "con_basemul_769", "pqf_polar_conbase8",
         "f" if p.endswith("Star") else "con_ntt_f_769")):
        start, end, body = function(text, public)
        old = text[start:end]
        # Helpers are appended after public routines; forward declarations suffice.
        const = "const " if public.startswith("con_") else ""
        new = f'''void {public}(int16_t *r, {const}int16_t *a, {const}int16_t *b)
{{
    if (pqf_polar_partial(r,a) || pqf_polar_partial(r,b)) {{
{body}
        return;
    }}
    for (size_t off=0; off<RL_KEM_N; off+=64) {{
        int16_t roots[8];
        for (size_t j=0;j<8;++j) {{
            int16_t z={roots}[64+(off+8*j)/16];
            roots[j]=(j&1)?(int16_t)-z:z;
        }}
        {vector}(r+off,a+off,b+off,vld1q_s16(roots));
    }}
}}'''
        text = text.replace(old, new, 1)
    forward = '''
#include <arm_neon.h>
#include <stddef.h>
static int pqf_polar_partial(const void *, const void *);
static void pqf_polar_base8(int16_t *, const int16_t *, const int16_t *, int16x8_t);
static void pqf_polar_conbase8(int16_t *, const int16_t *, const int16_t *, int16x8_t);
'''
    return text.replace('#include "ntt.h"', '#include "ntt.h"\n' + forward, 1)

TEST = r'''
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
#include <sys/mman.h>
#include <unistd.h>
void mq_poly_pointwise_mul(int16_t *,int16_t *,int16_t *);
void ref_mq_poly_pointwise_mul(int16_t *,int16_t *,int16_t *);
void con_poly_mul_ntt(int16_t *,const int16_t *,const int16_t *);
void ref_con_poly_mul_ntt(int16_t *,const int16_t *,const int16_t *);
static uint32_t state=163;
static int16_t word(void) { state^=state<<13;state^=state>>17;state^=state<<5;return (int16_t)state; }
int main(void) {
    size_t checks=0,page=(size_t)sysconf(_SC_PAGESIZE);
    for(int fn=0;fn<2;++fn) for(int c=0;c<512;++c) {
        int16_t input[4096],control[4096],other[4096];
        for(int j=0;j<4096;++j) input[j]=c==0?0:c==1?-32768:c==2?32767:word();
        for(int alias=0;alias<8;++alias) {
            memcpy(control,input,sizeof(input));memcpy(other,input,sizeof(input));
            int ao=1024,bo=2048;
            int ro=alias==0?0:alias==1?ao:alias==2?bo:alias==3?ao-1:alias==4?ao+1:alias==5?bo-1:alias==6?bo+1:ao+16;
            if(fn) {
                ref_con_poly_mul_ntt(control+ro,control+ao,control+bo);
                con_poly_mul_ntt(other+ro,other+ao,other+bo);
            } else {
                ref_mq_poly_pointwise_mul(control+ro,control+ao,control+bo);
                mq_poly_pointwise_mul(other+ro,other+ao,other+bo);
            }
            assert(!memcmp(control,other,sizeof(control)));++checks;
        }
        for(int edge=0;edge<2;++edge) {
            char *maps[3];int16_t *p[3];int16_t expected[1024];
            for(int j=0;j<3;++j) {
                maps[j]=mmap(NULL,page*3,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);assert(maps[j]!=MAP_FAILED);
                assert(!mprotect(maps[j]+page,page,PROT_READ|PROT_WRITE));
                p[j]=(void*)(maps[j]+page+(edge?page-2048:0));
                memcpy(p[j],input+j*1024,2048);
            }
            if(fn) {ref_con_poly_mul_ntt(expected,p[1],p[2]);con_poly_mul_ntt(p[0],p[1],p[2]);}
            else {ref_mq_poly_pointwise_mul(expected,p[1],p[2]);mq_poly_pointwise_mul(p[0],p[1],p[2]);}
            assert(!memcmp(expected,p[0],2048));
            assert(!memcmp(p[1],input+1024,2048)&&!memcmp(p[2],input+2048,2048));
            for(int j=0;j<3;++j)assert(!munmap(maps[j],page*3));
            ++checks;
        }
    }
    printf("PASS %zu full-int16 model, alias and exact-page cases\n",checks);
}
'''

def main():
    L.mkdir()
    for p in PARAMETERS:
        d = L / p
        d.mkdir()
        (d / "ntt.c").write_text(candidate(p))
        (d / "test.c").write_text(TEST)
        flags = ["clang", "-O3", "-fwrapv", "-fno-strict-aliasing", "-I" + str(REF / p)]
        names = re.findall(r"^(?:void|int32_t|int)\s+(\w+)\(", (REF / p / "ntt.c").read_text(), re.M)
        rename = ["-D" + n + "=ref_" + n for n in names]
        for tag, sanitize in (("native", []), ("sanitized", ["-fsanitize=address,undefined"])):
            run(d, "compile-ref-" + tag, flags + sanitize + rename + ["-c", REF / p / "ntt.c", "-o", d / ("ref-" + tag + ".o")])
            run(d, "compile-" + tag, flags + sanitize + ["-UNDEBUG", d / "ntt.c", d / "test.c", d / ("ref-" + tag + ".o"), "-o", d / tag])
            run(d, "test-" + tag, [d / tag])
        run(d, "compile-library", flags + ["-shared", d / "ntt.c", "-o", d / "candidate.dylib"])
        libs = {s: CT.CDLL(str(d / "candidate.dylib" if s == "candidate" else
                C.parent.parent / "pqforge/bundled-delivery-verification-20261202/modules/kem-30/lib" / ("lib" + p + ".so")))
                for s in ("reference", "candidate")}
        result = {}
        with budget.slot():
            for name in ("mq_poly_pointwise_mul", "con_poly_mul_ntt"):
                funcs = {s: getattr(lib, name) for s, lib in libs.items()}
                for fn in funcs.values():
                    fn.argtypes = [CT.c_void_p] * 3
                    fn.restype = None
                a,b,r = [(CT.c_int16 * 1024)(*[(j*29)%513-256 for j in range(1024)]) for _ in range(3)]
                values = {s: [] for s in funcs}
                for batch in range(90):
                    for side in (("reference","candidate") if batch%2==0 else ("candidate","reference")):
                        begin = time.perf_counter_ns()
                        for _ in range(256):
                            funcs[side](r,a,b)
                        values[side].append((time.perf_counter_ns()-begin)/256)
                stats = {s: dict(mean_ns=statistics.mean(v),median_ns=statistics.median(v)) for s,v in values.items()}
                gains = {m:100*(1-stats["candidate"][m]/stats["reference"][m]) for m in ("mean_ns","median_ns")}
                result[name] = dict(raw=values,statistics=stats,reductions_percent=gains)
                print("POLAR POINTWISE SCREEN",p,name,gains,flush=True)
        save(d / "screen.json",dict(status="PASS",source_sha256=sha(d/"ntt.c"),
             helper_sha256=sha(__file__),model_cases=10240,sanitizers=True,
             partial_overlap_fallback=True,exact_alias=True,statistics=result,full_kem_verified=False))
    save(L/"completed.json",dict(status="PASS",parameters=PARAMETERS,native_limit=4))

if __name__ == "__main__":
    main()
