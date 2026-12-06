"""Scalar 16-bit MasterCube round model, preserving official inverse constants."""
import struct
MASK=65535
RC=struct.unpack("<8H",bytes.fromhex("447370032e8a1913d308a385886a3f24"))

def rotate(x,n):return ((x>>n)|(x<<(16-n)))&MASK if n else x
def cross(rows):
    return [[rows[2*(i//2)][j]^rows[2*((i//2+1)%6)][j]^rows[2*((i//2+4)%6)][j]
        if i%2==0 else rows[2*(i//2)+1][j]^rows[2*((i//2+1)%6)+1][j]^rows[2*((i//2+4)%6)+1][j]
        for j in range(8)] for i in range(12)]
def swaprows(rows):return rows[:6]+[rows[i^1] for i in range(6,12)]
def mand(rows,left,a,b,c):
    src,dst=(0,6) if left else (6,0)
    for i in range(6):
        rows[dst+i]=[rows[dst+i][j]^(rotate(rows[src+i][j],a)&rotate(rows[src+i][j],b))^rotate(rows[src+i][j],c) for j in range(8)]
def columns(rows):
    old=[r[:] for r in rows]
    for i in (0,1):
        for j in range(8):
            a,b,c=(old[k+i][j] for k in (0,2,4))
            rows[i][j]=b^c;rows[2+i][j]=a^c;rows[4+i][j]=a^b^c
            a,b,c=(old[k+i][j] for k in (6,8,10))
            rows[6+i][j]=a^c;rows[8+i][j]=b^c;rows[10+i][j]=a^b^c
def shift(rows):
    return [[r[(j+(i if i<6 else -(i-6)))%8] for j in range(8)] for i,r in enumerate(rows)]
def mix(rows):return [[r[(j-2)%8]^r[j]^r[(j+2)%8] for j in range(8)] for r in rows]
def add(rows,n):rows[0]=[v^rc^n for v,rc in zip(rows[0],RC)]
def oracle(data,rounds,inverse=False):
    words=struct.unpack("<96H",data);rows=[list(words[i:i+8]) for i in range(0,96,8)]
    for n in (range(rounds-1,-1,-1) if inverse else range(rounds)):
        if inverse:
            add(rows,n+9);rows=mix(rows)
            rows=rows[6:]+rows[:6];rows=shift(rows);columns(rows);rows=rows[6:]+rows[:6]
            rows=cross(swaprows(rows))
            for left,a,b,c in ((False,8,9,0),(True,0,1,8),(False,14,5,0),
                (True,9,12,8),(False,14,5,0),(True,0,1,8)):mand(rows,left,a,b,c)
            rows=cross(swaprows(rows))
        else:
            rows=swaprows(cross(rows))
            for left,a,b,c in ((True,0,1,8),(False,14,5,0),(True,9,12,8),
                (False,14,5,0),(True,0,1,8),(False,8,9,0)):mand(rows,left,a,b,c)
            rows=swaprows(cross(rows));columns(rows);rows=shift(rows);rows=mix(rows);add(rows,n)
    return struct.pack("<96H",*(v for r in rows for v in r))
