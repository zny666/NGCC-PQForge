"""Draft unrolled Keccak rounds with symbolic rho/pi and chi register allocation."""
import random
from next_pair import H,R,sha,save,run,PY

source=R/"vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S"
text=source.read_text()
assert sha(source)==sha(H/"phoenix-theta-draft/keccak.S")
out=H/"phoenix-rename-draft"
out.mkdir()
MASK=(1<<64)-1
ROT=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
RC=(0x1,0x8082,0x800000000000808a,0x8000000080008000,
    0x808b,0x80000001,0x8000000080008081,0x8000000000008009,
    0x8a,0x88,0x80008009,0x8000000a,0x8000808b,0x800000000000008b,
    0x8000000000008089,0x8000000000008003,0x8000000000008002,
    0x8000000000000080,0x800a,0x800000008000000a,0x8000000080008081,
    0x8000000000008080,0x80000001,0x8000000080008008)
program=[]
lines=[".Lpermute:"]
mapping=list(range(25))

def emit(op,dst,*args):
    program.append((op,dst,*args))
    v=lambda r:f"v{r}.16b"
    if op=="zero": line=f"movi v{dst}.2d, #0"
    elif op=="rc": line=f"ldr d{dst}, [x1], #8"
    elif op=="rotate": line=f"xar v{dst}.2d, v{args[0]}.2d, v{args[1]}.2d, #{args[2]}"
    elif op=="mov": line=f"mov {v(dst)}, {v(args[0])}"
    else: line=f"{op} {v(dst)}, "+", ".join(v(r) for r in args)
    lines.append("    "+line)

for round_index in range(24):
    lines.append(f"    /* Round {round_index}: physical lanes allocated without rho/pi or chi copies. */")
    free=[r for r in range(32) if r not in mapping]
    parity,zero,temp=free[:5],free[5],free[6]
    for x in range(5):
        col=[mapping[x+5*y] for y in range(5)]
        emit("eor3",parity[x],*col[:3])
        emit("eor3",parity[x],parity[x],*col[3:])
    emit("zero",zero)
    for x in range(5):
        emit("rotate",temp,parity[(x+1)%5],zero,63)
        for y in range(5):
            p=mapping[x+5*y]
            emit("eor3",p,p,temp,parity[(x-1)%5])
    emit("zero",zero)
    result=[None]*25
    result[0]=mapping[0]
    scratch=next(r for r in free if r!=zero)
    for index in range(1,25):
        x,y=index%5,index//5
        destination=y+5*((2*x+3*y)%5)
        emit("rotate",scratch,mapping[index],zero,64-ROT[index])
        result[destination]=scratch
        scratch=mapping[index]
    assert None not in result and len(set(result))==25
    mapping=result
    for y in range(5):
        a,b,c,d,e=mapping[5*y:5*y+5]
        t0,t1=[r for r in range(32) if r not in mapping][:2]
        emit("bcax",t0,a,c,b)
        emit("bcax",t1,b,d,c)
        emit("bcax",c,c,e,d)
        emit("bcax",b,e,b,a)
        emit("bcax",a,d,a,e)
        mapping[5*y:5*y+5]=[t0,t1,c,a,b]
        assert len(set(mapping))==25
    constant=next(r for r in range(32) if r not in mapping)
    emit("rc",constant)
    emit("eor",mapping[0],mapping[0],constant)
final_mapping=list(mapping)
for logical in range(25):
    if mapping[logical]==logical: continue
    original=mapping[logical]
    if logical in mapping:
        displaced=mapping.index(logical)
        temporary=next(r for r in range(32) if r not in mapping)
        emit("mov",temporary,logical)
        mapping[displaced]=temporary
    emit("mov",logical,original)
    mapping[logical]=logical
assert mapping==list(range(25))
lines.append("    br x17")
prefix=text[:text.index(".Lpermute:\n")]
suffix=text[text.index(".Lstore_state:\n"):]
(out/"keccak.S").write_text(prefix+"\n".join(lines)+"\n"+suffix)

def rol(v,n): return ((v<<n)|(v>>(64-n if n else 64)))&MASK
def coordinate_oracle(state):
    a=[list(state[5*y:5*y+5]) for y in range(5)]
    for constant in RC:
        columns=[a[0][x]^a[1][x]^a[2][x]^a[3][x]^a[4][x] for x in range(5)]
        for y in range(5):
            for x in range(5): a[y][x]^=columns[(x-1)%5]^rol(columns[(x+1)%5],1)
        b=[[0]*5 for _ in range(5)]
        for y in range(5):
            for x in range(5): b[(2*x+3*y)%5][y]=rol(a[y][x],ROT[x+5*y])
        a=[[b[y][x]^((~b[y][(x+1)%5])&b[y][(x+2)%5]) for x in range(5)] for y in range(5)]
        a[0][0]^=constant
    return [v&MASK for row in a for v in row]

def interpret(state):
    regs=list(state)+[0]*7
    constants=iter(RC)
    for op,dst,*args in program:
        if op=="zero": value=0
        elif op=="rc": value=next(constants)
        elif op=="mov": value=regs[args[0]]
        elif op=="rotate": value=rol(regs[args[0]]^regs[args[1]],64-args[2])
        elif op=="eor3": value=regs[args[0]]^regs[args[1]]^regs[args[2]]
        elif op=="eor": value=regs[args[0]]^regs[args[1]]
        elif op=="bcax": value=regs[args[0]]^(regs[args[1]]&~regs[args[2]])
        else: raise AssertionError(op)
        regs[dst]=value&MASK
    return regs[:25]

# Mathematical execution belongs to an explicitly budgeted subprocess.
save(out/"program.json",program)
save(out/"draft-origin.json",dict(status="DRAFT_ASSEMBLY_ONLY_MODEL_PENDING",
    source=str(source),source_sha256=sha(source),kernel_sha256=sha(out/"keccak.S"),
    round_instructions=len(program),restoration_mov_instructions=sum(op[0]=="mov" for op in program),
    final_physical_lane_mapping=final_mapping,
    changed_scope="Unroll 24 rounds; rotate directly into free registers, rename chi outputs, restore canonical lanes once at return.",
    prerequisites="All four r28 main builds must pass; then independent oracle, ABI/guards, full API/KAT and three-way timing for every shared-assembly profile."))
run(out,"shape-compile",["clang","-c","-march=armv8.4-a+crypto+sha3",out/"keccak.S","-o",out/"kernel.o"])
print("PHOENIX RENAMING DRAFT COMPILED",len(program),"instructions",flush=True)
