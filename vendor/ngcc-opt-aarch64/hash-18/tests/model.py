"""Independent word/row model of the full MEGASCON permutation."""
MASK=(1<<64)-1
PERM=(1,7,5,2,4,6,0,3)
SHIFTS=((1,3,14,36),(2,5,23,60),(4,15,17,24),(7,9,12,40),
        (26,46,13,37),(49,6,50,25),(55,19,56,57),(58,47,61,28))


def rotate(x,n):
    return ((x<<n)|(x>>(64-n)))&MASK


def permute(data,rounds):
    words=[int.from_bytes(data[i:i+8],"little") for i in range(0,256,8)]
    for r in range(rounds):
        lanes=[words[i:i+4] for i in range(0,32,4)]
        nxt=[[0]*4 for _ in range(8)]
        for j in range(4):
            a,b,c,d,e,f,g,h=[row[j] for row in lanes]
            outputs=(a^((MASK^b)&c),e^((MASK^c)&a),d^((MASK^a)&b),
                     (MASK^b)^((MASK^e)&(MASK^f)),c^((MASK^f)&g),
                     f^((MASK^g)&h),g^((MASK^h)&d),h^((MASK^d)&e))
            for old,value in enumerate(outputs):
                nxt[PERM[old]][j]=value
        words=[]
        for row,shifts in zip(nxt,SHIFTS):
            for j in range(4):
                value=row[j]
                for delta,shift in enumerate(shifts,1):
                    value^=rotate(row[(j+delta)%4],shift)
                words.append(value)
        rc=0x9e3779b97f4a7c15^r
        rc=((rc^(rc>>30))*0xbf58476d1ce4e5b9)&MASK
        rc=((rc^(rc>>27))*0x94d049bb133111eb)&MASK
        words[0]^=rc^(rc>>31)
    return b"".join(x.to_bytes(8,"little") for x in words)


def absorb(data,message,blocks,rate):
    for block in range(blocks):
        mixed=bytearray(data)
        for j in range(rate):
            mixed[j]^=message[block*rate+j]
        data=permute(mixed,15)
    return data
