"""Generalize exact int16 NTT to seven-layer N=512/1024 schedules."""
from next_pair import H,R,run,save,sha,budget
from next_small_hash_trial import BASELINE
import json
import re
import statistics

REF=R/"vendor/ngcc/kem-30/Implementations/Reference_Implementation/x86"
PARAMS={"POLARLAC-256":(512,257,-255,4),
        "POLARLAC-512":(1024,257,-255,8),
        "POLARLAC-512-Star":(1024,769,-767,8)}


def roots(parameter):
    n,q,qi,minimum=PARAMS[parameter]
    source=(REF/parameter/"ntt.c").read_text()
    arrays=[]
    for name in ("f","fn"):
        text=re.search(rf"static const int16_t {name}\[128\] = \{{(.*?)\}};",source,re.S)[1]
        arrays.append(list(map(int,re.findall(r"-?\d+",text))))
    f,fn=arrays;assert len(f)==len(fn)==128
    factor=65536%q
    assert f[0]==factor
    generator=f[64]*pow(factor,-1,q)%q
    expected=[factor*pow(generator,int(f"{k:07b}"[::-1],2),q)%q for k in range(128)]
    assert f==expected and fn[:127]==[q-f[127-k] for k in range(127)]
    assert (n//2)//minimum==64
    return generator,fn[127],f,fn


def assembly(parameter):
    n,q,qi,minimum=PARAMS[parameter];_,scale,f,fn=roots(parameter)
    lines=["/* Exact signed-int16 seven-layer transform; parameter-specific roots. */",
        "#ifdef __APPLE__","#define F _pqf_polarlac_ntt","#define I _pqf_polarlac_intt",
        "#else","#define F pqf_polarlac_ntt","#define I pqf_polarlac_intt","#endif",".text"]
    tables=[]
    def emit(*s):lines.extend(s)
    def constant(zs):
        assert len(zs)==8
        tables.extend(zs+[((z*qi+32768)%65536)-32768 for z in zs])
    def loadz():emit("ldp q16, q19, [x9], #32")
    def product():
        emit("smull v2.4s, v1.4h, v16.4h","smull2 v3.4s, v1.8h, v16.8h",
            "mul v4.8h, v1.8h, v19.8h","smull v5.4s, v4.4h, v18.4h",
            "smull2 v6.4s, v4.8h, v18.8h","sub v2.4s, v2.4s, v5.4s",
            "sub v3.4s, v3.4s, v6.4s","shrn v7.4h, v2.4s, #16","shrn2 v7.8h, v3.4s, #16")
    def butterfly(inv):
        if inv:
            emit("sub v4.8h, v0.8h, v1.8h","add v0.8h, v0.8h, v1.8h","mov v1.16b, v4.16b")
            product();emit("mov v1.16b, v7.16b")
        else:
            product();emit("sub v1.8h, v0.8h, v7.8h","add v0.8h, v0.8h, v7.8h")
    lengths=[n//2>>stage for stage in range(7)]
    offsets={};k=1
    for length in lengths:offsets[length]=k;k+=n//(2*length)
    assert k==128
    inverse_offsets={};k=0
    for length in reversed(lengths):inverse_offsets[length]=k;k+=n//(2*length)
    def high(inv):
        for length in (list(reversed(lengths)) if inv else lengths):
            if length<16:continue
            group=f"L{'i' if inv else 'f'}{length}g";inner=f"L{'i' if inv else 'f'}{length}v"
            emit("mov x1, x0",f"mov w2, #{n//(2*length)}",group+":");loadz()
            emit("mov x3, x1",f"add x4, x1, #{length*2}",f"mov w5, #{length//8}",inner+":",
                "ldr q0, [x3]","ldr q1, [x4]")
            butterfly(inv)
            emit("str q0, [x3], #16","str q1, [x4], #16","subs w5, w5, #1","b.ne "+inner,
                f"add x1, x1, #{length*4}","subs w2, w2, #1","b.ne "+group)
            for group_index in range(n//(2*length)):
                z=(fn[inverse_offsets[length]+group_index] if inv else f[offsets[length]+group_index])
                constant([z]*8)
    def tail(inv):
        low=[length for length in lengths if length<16]
        if inv:low.reverse()
        label="Litail" if inv else "Lftail"
        emit("mov x1, x0",f"mov w2, #{n//16}",label+":","ldp q0, q1, [x1]")
        for length in low:
            if length<8:
                shape="2d" if length==4 else "4s"
                emit(f"uzp1 v20.{shape}, v0.{shape}, v1.{shape}",f"uzp2 v21.{shape}, v0.{shape}, v1.{shape}",
                    "mov v0.16b, v20.16b","mov v1.16b, v21.16b")
            loadz();butterfly(inv)
            if length<8:
                emit(f"zip1 v20.{shape}, v0.{shape}, v1.{shape}",f"zip2 v21.{shape}, v0.{shape}, v1.{shape}",
                    "mov v0.16b, v20.16b","mov v1.16b, v21.16b")
        emit("stp q0, q1, [x1], #32","subs w2, w2, #1","b.ne "+label)
        for block in range(n//16):
            for length in low:
                zs=[]
                for group in range(16//(2*length)):
                    index=block*(16//(2*length))+group
                    z=fn[inverse_offsets[length]+index] if inv else f[offsets[length]+index]
                    zs.extend([z]*length)
                constant(zs)
    for inv in (False,True):
        name,table=("I","Litable") if inv else ("F","Lftable")
        emit(".p2align 4",".globl "+name,name+":",f"adrp x9, {table}@PAGE",
            f"add x9, x9, {table}@PAGEOFF",f"mov w6, #{q}","dup v18.8h, w6")
        before=len(tables)
        if not inv:high(False)
        tail(inv)
        if inv:
            high(True);loadz();constant([scale]*8)
            emit("mov x1, x0",f"mov w2, #{n//8}","Liscale:","ldr q1, [x1]")
            product();emit("str q7, [x1], #16","subs w2, w2, #1","b.ne Liscale")
        emit("ret",".p2align 4",table+":")
        chunk=tables[before:]
        for i in range(0,len(chunk),8):emit(".short "+", ".join(map(str,chunk[i:i+8])))
    return "\n".join(lines)+"\n"


def main():
    lane=H/"polarlac-large-screen-01";lane.mkdir()
    results={}
    for p,(n,q,qi,minimum) in PARAMS.items():
        work=lane/p;work.mkdir();g,scale,_,_=roots(p)
        (work/"whole.S").write_text(assembly(p))
        run(work,"compile",["clang","-O2","-std=gnu11","-fwrapv",f"-DN={n}",f"-DQ={q}",
            f"-DQINV={qi}",f"-DMINLEN={minimum}",f"-DGENERATOR={g}",f"-DROOTFACTOR={65536%q}",f"-DSCALE={scale}",
            H/"next_polarlac_large_micro.c",work/"whole.S","-o",work/"runner"])
        lib=BASELINE/"kem-30/lib"/("lib"+p+".so")
        run(work,"correctness",[work/"runner",lib,"check"])
        run(work,"timing",[work/"runner",lib,"time"])
        raw=json.loads((work/"timing.log").read_text());assert len(raw["records"])==360
        for inv in (0,1):
            for batch in range(90):
                rows=[r for r in raw["records"] if r["batch"]==batch and r["inverse"]==inv]
                assert len(rows)==2 and rows[0]["checksum"]==rows[1]["checksum"]
        stats={inv:{clock:{side:{metric:fn([r[clock]/1024 for r in raw["records"] if r["inverse"]==inv and r["side"]==side])
            for metric,fn in (("mean",statistics.mean),("median",statistics.median))}
            for side in ("reference","candidate")} for clock in ("wall_ns","cpu_ns")} for inv in (0,1)}
        gains={inv:{clock:{metric:100*(1-v["candidate"][metric]/v["reference"][metric])
            for metric in ("mean","median")} for clock,v in clocks.items()} for inv,clocks in stats.items()}
        result=dict(status="PASS",transform_only=True,stats=stats,reduction_percent=gains,
            assembly_sha256=sha(work/"whole.S"),generator=g,scale=scale)
        save(work/"summary.json",result);results[p]=result
        print("LARGE POLARLAC TRANSFORM",p,json.dumps(gains),flush=True)
    save(lane/"summary.json",dict(status="PASS",parameters=results))


if __name__=="__main__":main()
