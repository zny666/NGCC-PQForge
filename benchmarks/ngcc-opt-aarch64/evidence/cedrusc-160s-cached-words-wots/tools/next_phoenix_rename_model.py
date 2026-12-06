"""Independently execute generated instructions against coordinate-form Keccak."""
import hashlib
import json
from pathlib import Path
import random

ROOT=Path(__file__).resolve().parent/"phoenix-rename-draft"
MASK=(1<<64)-1
ROT=((0,36,3,41,18),(1,44,10,45,2),(62,6,43,15,61),
     (28,55,25,21,56),(27,20,39,8,14))
RC=(0x1,0x8082,0x800000000000808a,0x8000000080008000,
    0x808b,0x80000001,0x8000000080008081,0x8000000000008009,
    0x8a,0x88,0x80008009,0x8000000a,0x8000808b,0x800000000000008b,
    0x8000000000008089,0x8000000000008003,0x8000000000008002,
    0x8000000000000080,0x800a,0x800000008000000a,0x8000000080008081,
    0x8000000000008080,0x80000001,0x8000000080008008)

def rotate(x,n):
    n%=64
    return ((x<<n)|(x>>(64-n)))&MASK

def oracle(state):
    # Index the model by (x,y), rather than the assembly's linear physical lanes.
    a={(x,y):state[x+5*y] for x in range(5) for y in range(5)}
    for constant in RC:
        c={x:0 for x in range(5)}
        for x in range(5):
            for y in range(5): c[x]^=a[x,y]
        d={x:c[(x+4)%5]^rotate(c[(x+1)%5],1) for x in range(5)}
        b={}
        for x in range(5):
            for y in range(5):
                b[y,(2*x+3*y)%5]=rotate(a[x,y]^d[x],ROT[x][y])
        a={(x,y):b[x,y]^((~b[(x+1)%5,y])&b[(x+2)%5,y])
           for x in range(5) for y in range(5)}
        a[0,0]^=constant
    return [a[x,y]&MASK for y in range(5) for x in range(5)]

program=json.loads((ROOT/"program.json").read_text())
def execute(state):
    regs=list(state)+[0]*7
    constant=0
    for op,dst,*args in program:
        assert 0<=dst<32
        if op=="zero": value=0
        elif op=="rc":
            value=RC[constant]
            constant+=1
        elif op=="mov": value=regs[args[0]]
        elif op=="rotate": value=rotate(regs[args[0]]^regs[args[1]],-args[2])
        elif op=="eor3": value=regs[args[0]]^regs[args[1]]^regs[args[2]]
        elif op=="eor": value=regs[args[0]]^regs[args[1]]
        elif op=="bcax": value=regs[args[0]]^(regs[args[1]]&~regs[args[2]])
        else: raise AssertionError(op)
        regs[dst]=value&MASK
    assert constant==24
    return regs[:25]

def check():
    zero=oracle([0]*25)
    assert zero[:4]==[0xf1258f7940e1dde7,0x84d5ccf933c0478a,0xd598261ea65aa9ee,0xbd1547306f80494d]
    rng=random.Random(0x34C19)
    cases=[[0]*25,[MASK]*25]
    cases+=[[MASK if i==j else 0 for i in range(25)] for j in range(25)]
    cases+=[[rng.getrandbits(64) for _ in range(25)] for _ in range(128)]
    records=[]
    for index,state in enumerate(cases):
        expected=oracle(state)
        assert execute(state)==expected,index
        records.append(dict(input=state,output=expected))
    report=dict(status="PASS",cases=len(records),rounds=24,
        program_sha256=hashlib.sha256((ROOT/"program.json").read_bytes()).hexdigest(),
        assembly_sha256=hashlib.sha256((ROOT/"keccak.S").read_bytes()).hexdigest(),
        zero_state_first_four_lanes_known_answer=True,records=records,
        scope="Instruction-level symbolic register execution versus independent (x,y) coordinate model.",
        limitations="Draft model only; compiled native oracle, ABI/guards, API/KAT, parent/main verification and performance still required.")
    (ROOT/"integer-model.json").write_text(json.dumps(report,indent=2)+"\n")
    print("RENAMED KECCAK MODEL PASS",len(records),flush=True)

if __name__=="__main__": check()
