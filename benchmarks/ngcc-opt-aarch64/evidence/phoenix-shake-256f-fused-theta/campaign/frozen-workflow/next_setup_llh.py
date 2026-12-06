"""LLH32 six groups of four words, nonlinear columns SIMD, table gathers."""
import shutil
import sys
from next_pair import R,paths,sha,save
name=sys.argv[1]
identity,parameter,lane=paths(name)
assert name=="llh256"
lane.mkdir()
for side in ("installed","candidate"):
    root=lane/side/"project"; root.mkdir(parents=True)
    for folder in ("tools","src","include","cmake","tests","metadata"):
        shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
    shutil.copy2(R/"CMakeLists.txt",root/"CMakeLists.txt")
    (root/"vendor").mkdir()
    (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
    base=root/"vendor/ngcc-opt-aarch64"/identity
    base.parent.mkdir()
    shutil.copytree(R/"vendor/ngcc-opt-aarch64"/identity,base)
lines=[
    "/* Four 32-bit words per vector; six row groups. Nonlinear layer",
    " * evaluates four columns at once; table lookup preserves mix families.",
    " * Unaligned ordinary memory is supported; x18 is untouched. */",
    ".p2align 4",".globl FN(pqf_llh32)",
    "#ifndef __APPLE__",".type FN(pqf_llh32), %function","#endif",
    "FN(pqf_llh32):",
]
def emit(s): lines.append("    "+s)
emit("cbz w2, .Lllh32_neon_empty")
emit("stp d8, d9, [sp, #-64]!")
for a,b,off in ((10,11,16),(12,13,32),(14,15,48)): emit(f"stp d{a}, d{b}, [sp, #{off}]")
for a,b,off in ((0,1,0),(2,3,32),(4,5,64)): emit(f"ldp q{a}, q{b}, [x0, #{off}]")
emit("adr x4, .Lllh32_neon_tables")
for a,b in ((16,17),(18,19),(20,21),(22,23),(24,25),(26,27)):
    emit(f"ldp q{a}, q{b}, [x4], #32")
emit("movi v29.16b, #64")
emit("movi v30.4s, #32")
emit("movi v31.16b, #0")
lines.append(".Lllh32_neon_round:")
for j in range(6):
    emit(f"and v12.16b, v{(j+1)%6}.16b, v{(j+3)%6}.16b")
    emit(f"eor3 v{6+j}.16b, v{j}.16b, v{(j+2)%6}.16b, v12.16b")
    if j in (0,1,3,4): emit(f"mvn v{6+j}.16b, v{6+j}.16b")
for j in range(6):
    emit(f"tbl v12.16b, {{v6.16b, v7.16b, v8.16b, v9.16b}}, v{16+j}.16b")
    emit(f"sub v14.16b, v{16+j}.16b, v29.16b")
    emit("tbx v12.16b, {v10.16b, v11.16b}, v14.16b")
    emit("ext v13.16b, v12.16b, v12.16b, #4")
    emit("eor v13.16b, v13.16b, v12.16b")
    emit("ext v14.16b, v13.16b, v13.16b, #8")
    emit("eor v14.16b, v14.16b, v13.16b")
    emit(f"eor v{j}.16b, v14.16b, v12.16b")
    emit(f"sub v28.4s, v{22+j}.4s, v30.4s")
    emit(f"ushl v12.4s, v{j}.4s, v{22+j}.4s")
    emit(f"ushl v13.4s, v{j}.4s, v28.4s")
    emit(f"orr v{j}.16b, v12.16b, v13.16b")
emit("ldr w3, [x1], #4")
emit("ins v31.s[3], w3")
emit("eor v5.16b, v5.16b, v31.16b")
emit("subs w2, w2, #1")
emit("b.ne .Lllh32_neon_round")
for a,b,off in ((0,1,0),(2,3,32),(4,5,64)): emit(f"stp q{a}, q{b}, [x0, #{off}]")
for a,b,off in ((10,11,16),(12,13,32),(14,15,48)): emit(f"ldp d{a}, d{b}, [sp, #{off}]")
emit("ldp d8, d9, [sp], #64")
lines.append(".Lllh32_neon_empty:")
emit("ret")
lines.extend(["#ifndef __APPLE__",".size FN(pqf_llh32), .-FN(pqf_llh32)","#endif",".p2align 4",".Lllh32_neon_tables:"])
families=((4,9,18,23),(8,1,22,15),(12,17,6,3),(20,5,10,19),(0,21,14,11),(16,13,2,7))
for family in families: emit(".byte "+", ".join(str(w*4+b) for w in family for b in range(4)))
sigma=(3,16,13,26,8,29,2,23,21,18,31,28,10,15,4,9,7,20,17,30,12,1,6,27)
for j in range(6): emit(".word "+", ".join(map(str,sigma[j*4:j*4+4])))
asm=lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-16/asm/llh.S"
original=asm.read_text()
start=original.index(".p2align 4")
end=original.index("/* LLH register-resident scalar core",start) if original.count("/* LLH register-resident scalar core")>1 else original.index("/*",original.index(".size FN(pqf_llh32)"))
asm.write_text(original[:start]+"\n".join(lines)+"\n\n"+original[end:])
assert asm.read_text()[asm.read_text().index("/*",asm.read_text().index(".Lllh32_neon_tables:")):] == original[end:]
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_functions=["pqf_llh32"],all_other_assembly_unchanged=True,hash_c_sources_unchanged=True,asm_sha256=sha(asm)))
save(lane/"frozen-inputs.json",{"reference_receipt":sha(R/"vendor/ngcc/upstream.json"),"reference_root":str(R/"vendor/ngcc"),
    "sources":{str(p.relative_to(lane)):sha(p) for side in ("installed","candidate") for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    "note":"Only LLH32 permutation changed to four-lane SIMD; API, buffering, padding and other word sizes unchanged."})
print("STAGED",name,str(lane),flush=True)
