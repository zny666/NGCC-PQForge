"""Sparse frozen trial: scalar state/key0, SIMD key1, unchanged DBL."""
import re
import shutil
import sys
from next_pair import R, paths, sha, save

name = sys.argv[1]
identity, parameter, lane = paths(name)
assert name.startswith("mofang")
lane.mkdir()
for side in ("installed", "candidate"):
    root = lane / side / "project"
    root.mkdir(parents=True)
    for folder in ("tools", "src", "include", "cmake", "tests", "metadata"):
        shutil.copytree(R / folder, root / folder, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copy2(R / "CMakeLists.txt", root / "CMakeLists.txt")
    (root / "vendor").mkdir()
    (root / "vendor/ngcc").symlink_to(R / "vendor/ngcc", target_is_directory=True)
    dest = root / "vendor/ngcc-opt-aarch64" / identity
    dest.parent.mkdir()
    shutil.copytree(R / "vendor/ngcc-opt-aarch64" / identity, dest)

lines = [
    "/* DM splits independent work across integer and SIMD execution units.",
    " * x19-x27 hold state, x9-x17 hold key0, v18-v26 hold key1.",
    " * x18 is untouched; all used callee-saved GPRs are preserved. */",
    ".p2align 4",
    ".globl FN(pqf_mofang_dm)",
    "FN(pqf_mofang_dm):",
    "    stp x19, x20, [sp, #-80]!",
    "    stp x21, x22, [sp, #16]",
    "    stp x23, x24, [sp, #32]",
    "    stp x25, x26, [sp, #48]",
    "    stp x27, x28, [sp, #64]",
    "    movi v31.16b, #0",
    "    mov x6, x2",
]
def emit(s): lines.append("    " + s)
def sbox(a,b,c):
    for s in (f"and x28, x{b}, x{c}",f"eor x{a}, x{a}, x28",
              f"and x28, x{a}, x{c}",f"eor x{b}, x{b}, x28",
              f"orr x28, x{a}, x{b}",f"eor x{c}, x{c}, x28"): emit(s)
def rotate(d,s,n):
    if n: emit(f"ror x{d}, x{s}, #{64-n}")
    elif d != s: emit(f"mov x{d}, x{s}")
def add():
    for i in range(9):
        emit(f"fmov x28, d{18+i}")
        emit(f"eor x{19+i}, x{19+i}, x{9+i}")
        emit(f"eor x{19+i}, x{19+i}, x28")
for i in range(9):
    emit(f"ldr x{19+i}, [x0, #{8*i}]")
    emit(f"ldr x{9+i}, [x1, #{8*i}]")
    emit(f"ldr d{18+i}, [x1, #{72+8*i}]")
add()
emit("mov w7, #8")
lines.append(".Lmf_dm_pair:")
for odd in (0,1):
    sbox(9,10,11)
    rotate(9,9,1)
    emit("mov x28, x10")
    for d,s,n in ((10,13,5),(13,12,0),(12,11,17),(11,17,11),(17,15,59),(15,28,41)):
        rotate(d,s,n)
    emit("mov x28, x14")
    rotate(14,16,31)
    rotate(16,28,47)
    emit("MF_SBOX 18,19,20")
    emit("MF_P1 18,19,20,21,22,23,24,25,26, 3,7,19,43,53,61,0,29,37")
    emit("ldr x8, [x6], #8")
    emit("fmov d28, x8")
    emit("eor v18.16b, v18.16b, v28.16b")
    for base in (19,22,25): sbox(base,base+1,base+2)
    for scratch,col in ((3,0),(8,1),(5,2)):
        emit(f"eor x{scratch}, x{19+col}, x{22+col}")
        emit(f"eor x{scratch}, x{scratch}, x{25+col}")
    emit("eor x4, x3, x5")
    for base in (19,22,25):
        for col,scratch in ((0,5),(1,4),(2,8)):
            emit(f"eor x{base+col}, x{base+col}, x{scratch}")
    rotations = (0,24,48,8,32,56,16,40,7) if odd else (0,3,6,9,12,15,18,21,24)
    for i,n in enumerate(rotations): rotate(19+i,19+i,n)
    add()
emit("subs w7, w7, #1")
emit("b.ne .Lmf_dm_pair")
for i in range(9):
    emit(f"ldr x28, [x0, #{8*i}]")
    emit(f"eor x{19+i}, x{19+i}, x28")
for i in range(9): emit(f"str x{19+i}, [x0, #{8*i}]")
for a,b,offset in ((21,22,16),(23,24,32),(25,26,48),(27,28,64)):
    emit(f"ldp x{a}, x{b}, [sp, #{offset}]")
emit("ldp x19, x20, [sp], #80")
emit("ret")
asm = lane / "candidate/project/vendor/ngcc-opt-aarch64/hash-19/asm/mofang.S"
original = asm.read_text()
start = original.index(".p2align 4\n.globl FN(pqf_mofang_dm)")
end = original.index("/* DBL key2",start)
asm.write_text(original[:start] + "\n".join(lines) + "\n\n" + original[end:])
assert asm.read_text()[asm.read_text().index("/* DBL key2"):] == original[end:]
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_functions=["pqf_mofang_dm"],
    hash_c_sources_unchanged=True,dbl_assembly_unchanged=True,asm_sha256=sha(asm)))
save(lane/"frozen-inputs.json",{"reference_receipt":sha(R/"vendor/ngcc/upstream.json"),
    "reference_root":str(R/"vendor/ngcc"),"sources":{str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
    for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    "note":"DM scalar state/key0 with SIMD key1; all hash C and DBL unchanged."})
print("STAGED",name,str(lane),flush=True)
