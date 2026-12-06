"""Independent WChain V2 integer recurrence and bitstream hash."""
from functools import reduce
from operator import xor
from next_pair import H
import sys
sys.path.insert(0,str(H.parent/"breadth-r05"))
from parent_wchain_oracle import MASK,ME,rot,sbox

PI=(0x243f,0x6a88,0x85a3,0x08d3,0x1319,0x8a2e,0x0370,0x7344,
    0xa409,0x3822,0x299f,0x31d0,0x082e,0xfa98,0xec4e,0x6c89,
    0x4528,0x21e6,0x38d0,0x1377,0xbe54,0x66cf,0x34e9,0x0c6c)
CROSS=(9,12,8,13,16,2,15,1,5)
INDEX=((0,1,2,3,7),(1,2,3,4,8),(2,3,4,5,0),
       (3,4,5,6,1),(4,5,6,7,2),(5,6,7,8,3),
       (6,7,8,0,4),(7,8,0,1,5),(8,0,1,2,6))
LEFT=((5,22,3,28,27),(39,59,45,3,9),(54,6,20,8,48),
      (0,57,55,46,28),(61,38,0,44,52),(29,10,37,19,7),
      (56,5,50,27,13),(40,10,11,54,14),(3,38,36,17,13))
RIGHT=((16,33,14,39,38),(60,16,2,24,30),(9,25,39,27,3),
       (21,14,12,3,49),(40,17,43,23,31),(34,15,42,24,12),
       (59,8,53,30,16),(50,20,21,0,24),(8,43,41,22,18))
DELTA=(11,21,19,21,43,5,3,10,5)
assert all(tuple((v+d)%64 for v in left)==right for left,right,d in zip(LEFT,RIGHT,DELTA))

def mef(a,b):
    out=[]
    for half in (0,9):
        nonlinear=sbox([rot(a[half+i],ME[i]) for i in range(9)])
        out.extend(v^b[half+i] for i,v in enumerate(nonlinear))
    return out

def compress(state,block):
    assert len(state)==18 and len(block)==288
    words=[int.from_bytes(block[i:i+8],"big") for i in range(0,288,8)]
    previous2,previous1=words[:18],words[18:];x=list(state)
    for j,c in enumerate(PI):
        inject=previous2 if j==0 else previous1 if j==1 else mef(previous1,previous2)
        nonlinear=[]
        for half in (0,9):nonlinear.extend(sbox([x[half+i]^inject[half+i]^(c<<(half+i)) for i in range(9)]))
        cl=[nonlinear[i] for i in CROSS];cr=[nonlinear[(i+9)%18] for i in CROSS]
        x=[reduce(xor,(rot(cl[k],n) for k,n in zip(indices,amounts))) for indices,amounts in zip(INDEX,LEFT)]
        x.extend(reduce(xor,(rot(cr[k],n) for k,n in zip(indices,amounts))) for indices,amounts in zip(INDEX,RIGHT))
        if j>=2:previous2,previous1=previous1,inject
    final=mef(previous1,previous2)
    return [a^b^c for a,b,c in zip(x,final,state)]

def digest(message,bits):
    assert 0<=bits<=len(message)*8
    full,partial=divmod(bits,8);offset=full-full%288
    blocks=[message[i:i+288] for i in range(0,offset,288)]
    last=bytearray(288);last[:full-offset]=message[offset:full]
    last[full-offset]=((message[full]&(255<<(8-partial)))|(128>>partial)) if partial else 128
    blocks.append(bytes(last))
    previous2=previous1=[0]*18;sigma=bytes(288)
    for block in blocks:
        sigma=bytes(a^b for a,b in zip(sigma,block));out=compress(previous1,block)
        previous2,previous1=previous1,[a^b for a,b in zip(out,previous2)]
    final=compress(previous1,sigma)
    return b"".join(v.to_bytes(8,"big") for v in final[:16])
