#!/usr/bin/env python3
"""Release-gated full KAT, primitive, bit-padding, alias and ABI differential driver."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CACHE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization")
BASELINE = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules")
MASK64 = (1 << 64) - 1
MASK32 = (1 << 32) - 1


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rot(x, n, width=64):
    n %= width
    mask = (1 << width) - 1
    return ((x << n) | (x >> ((width - n) % width))) & mask


def nl_sbox():
    files = list((ROOT / "vendor/ngcc/hash-21").rglob("CryptHash_AlgorithmInstance.c"))
    path = next(p for p in files if p.parent.name == "Neulaser-512")
    block = path.read_text().split("NL_SBOX[256] = {", 1)[1].split("};", 1)[0]
    result = [int(x, 16) for x in re.findall(r"0x[0-9a-fA-F]+", block)]
    assert len(result) == 256
    return result


def nl_f(a, b, c, d, sbox):
    add = (a+b) & MASK32
    xor = c ^ d
    u = ((add << 16) | (xor >> 16)) & MASK32
    v = ((xor << 16) | (add >> 16)) & MASK32
    def sub(x):
        return sum(sbox[(x >> i) & 255] << i for i in (0,8,16,24))
    pl = sub(u ^ rot(u,2,32) ^ rot(u,10,32) ^ rot(u,18,32) ^ rot(u,24,32))
    pr = sub(v ^ rot(v,8,32) ^ rot(v,14,32) ^ rot(v,22,32) ^ rot(v,30,32))
    return ((pl ^ rot(b,8,32)) + pr) & MASK32


def nl_update(words, mu, round_, sbox):
    p = MASK32 - 4
    s = [words[i*16:(i+1)*16] for i in range(mu)]
    phi = []
    for row in s:
        lin = sum(x*c for x,c in zip([row[j] for j in (0,4,9,13,15)],
                                    (8193,16777217,4194304,9,524288))) % p
        phi.append((lin + nl_f(row[15],row[10],row[5],row[0],sbox)) % p)
    tabs = {3:((0,1),(1,2),(2,0),(1,0)), 4:((0,1),(2,0),(1,3),(3,2)),
            5:((0,1),(2,4),(3,1),(4,3))}
    gamma = []
    for i in range(mu):
        pairs = [[(i+round_%mu+o)%mu for o in pair] for pair in tabs[mu]]
        ax,bx = pairs[0]; ay,by = pairs[1]; az,bz = pairs[2]; aw,bw = pairs[3]
        x = s[ax][14] ^ rot(s[bx][9],7,32)
        y = (s[ay][9] + s[by][6]) & MASK32
        z = s[az][6] ^ rot(s[bz][1],11,32)
        w = (s[aw][1] + s[bw][14]) & MASK32
        gamma.append(nl_f(x,y,z,w,sbox) ^
                     rot(0x9e3779b9 ^ round_ ^ i,(round_+i)&31,32))
    out = []
    for i,row in enumerate(s):
        t = row[1:] + [0]
        for dst,src,offset,n in ((3,4,1,5),(7,8,2,13),(11,12,1 if mu==3 else 3,21)):
            t[dst] = (row[src] ^ rot(gamma[(i+offset)%mu],n,32)) % p
        t[15] = (phi[i] ^ gamma[i]) % p
        out.extend(t)
    return out


def taichi_model(words, b):
    state = [1,0,0,0,0,0,0]
    rc = []
    for _ in range(120):
        rc.append(sum(x<<n for x,n in zip(state,(0,2,3,6,13,28,59))))
        state = [state[6],state[0]^state[6],*state[1:6]]
    n1 = (0,1,2,4,3,5,6,7,13,14,15,16,15,18,11,20)
    n2 = (1,2,4,3,5,6,0,11,8,9,10,12,17,14,19,13)
    rotations = (8,0,0,0,0,0,23,62,35,14,48,1,57,63,58,22)
    cur = words[:]
    for r in range(12):
        linear = [0]*30
        for col in range(5):
            y = [cur[i*5+col] for i in range(6)]
            for a,c,n in zip(n1,n2,rotations):
                y.append(y[a] ^ rot(y[c],n))
            for row,n in enumerate((0,15,48,63,6,33)):
                linear[row*5+col] = rot(y[16+row],n)
        nxt = [0]*30
        for row in range(6):
            a0,a1,a2,a3,a4 = linear[row*5:row*5+5]
            t = (a1^(a0&a1)^a2^(a1&a2)^a3^(a3&a4),
                 MASK64^a1^(a0&a3)^(a1&a3)^a4^(a2&a4),
                 (a1&a2)^a3^(a2&a3)^a4^(a0&a4),
                 (a0&a2)^(a1&a3)^(a2&a3)^a4,
                 a0^(a2&a3)^(a1&a4))
            for col,value in enumerate(t):
                nxt[10*(row*5+col+1)%31-1] = value
        for j in range(5):
            nxt[j] ^= rc[(b-1)*60+5*r+j]
        cur = nxt
    return cur


def qsh_model(words, width, rounds):
    mask = (1 << width)-1
    cur = words[:]
    def idx(a,b,c): return 16*a+4*c+b
    def g(indices):
        a,b,c,d = [cur[i] for i in indices]
        a=(a+rot(b,1,width))&mask; d=rot(d^a,width//2,width)
        c=(c+rot(d,width//2-1,width))&mask; b=rot(b^c,width//2-4,width)
        a=(a+b)&mask; d=rot(d^a,width//4,width)
        c=(c+rot(d,width//4,width))&mask; b=rot(b^c,width//4-1,width)
        for i,x in zip(indices,(a,b,c,d)): cur[i]=x
    def along(kind):
        for a in range(4):
            for b in range(4):
                if kind==0: indices=[idx(k,a,b) for k in range(4)]
                elif kind==1: indices=[idx(k,(a+k)%4,b) for k in range(4)]
                else: indices=[idx(a,k,(b+k)%4) for k in range(4)]
                g(indices)
    for _ in range(rounds):
        for kind in (0,1,2): along(kind)
    along(0)
    return cur


def guarded_call(fn, words, width, arg):
    data = b"".join(x.to_bytes(width//8,"little") for x in words)
    guard = b"\xa5"*19
    buffer = C.create_string_buffer(guard+data+guard,len(data)+38)
    fn(C.byref(buffer,19),arg)
    assert buffer.raw[:19] == buffer.raw[-19:] == guard, "state guard"
    raw = buffer.raw[19:-19]
    return [int.from_bytes(raw[i:i+width//8],"little") for i in range(0,len(raw),width//8)]


def primitive_checks(identity, parameter, libs, rng, abi):
    ref, opt = libs
    checks = 0
    functions = []
    if identity == "hash-21":
        sbox = nl_sbox()
        opt.pqf_nl_red64.argtypes = [C.c_uint64]
        opt.pqf_nl_red64.restype = C.c_uint32
        opt.pqf_nl_f.argtypes = [C.c_uint32]*4
        opt.pqf_nl_f.restype = C.c_uint32
        opt.pqf_nl_sbox_word.argtypes = [C.c_uint32]
        opt.pqf_nl_sbox_word.restype = C.c_uint32
        opt.pqf_nl_linear.argtypes = [C.c_void_p]
        opt.pqf_nl_linear.restype = C.c_uint32
        opt.pqf_nl_update_probe.argtypes = [C.c_void_p,C.c_uint32]
        opt.pqf_nl_update_probe.restype = None
        p = MASK32-4
        values = [0,1,p-1,p,p+1,MASK32,1<<32,(1<<64)-1]
        values += [rng.getrandbits(64) for _ in range(256)]
        for x in values:
            assert opt.pqf_nl_red64(x) == x%p, ("reduction",x)
            checks += 1
        for x in range(256):
            word=x*0x01010101
            assert opt.pqf_nl_sbox_word(word)==sbox[x]*0x01010101,("Sbox",x)
            checks += 1
        mu = {512:3,768:4,1024:5}[int(parameter.rsplit("-",1)[1])]
        for _ in range(64):
            args = [rng.getrandbits(32) for _ in range(4)]
            assert opt.pqf_nl_f(*args) == nl_f(*args,sbox), ("F",args)
            words = [rng.getrandbits(32) for _ in range(16)]
            a = (C.c_uint32*16)(*words)
            expected = sum(words[j]*c for j,c in zip((0,4,9,13,15),
                           (8193,16777217,4194304,9,524288)))%p
            assert opt.pqf_nl_linear(a) == expected, "linear reduction"
            checks += 2
        for r in (0,1,31,32,33,63,64,0xfffffffe):
            words = [rng.getrandbits(32) for _ in range(mu*16)]
            assert guarded_call(opt.pqf_nl_update_probe,words,32,r) == nl_update(words,mu,r,sbox)
            checks += 1
        # Keep state storage alive through ABI calls.
        abi_state = (C.c_uint32*80)()
        functions = [(opt.pqf_nl_red64,[MASK64,0,0,0]),
                     (opt.pqf_nl_f,[1,2,3,4]),(opt.pqf_nl_linear,[C.addressof(a),0,0,0]),
                     (opt.pqf_nl_sbox_word,[0xff00a55a,0,0,0]),
                     (opt.pqf_nl_update_probe,[C.addressof(abi_state),0,0,0])]
    else:
        if identity=="hash-23":
            symbol, count, widths, rounds = "Qilinf",49,(64,),(0,1,2,12,14,16)
        elif identity=="hash-24":
            symbol, count, widths, rounds = None,64,(32,64),(0,1,2,9,18)
        elif identity=="hash-25":
            symbol, count, widths, rounds = "pqf_taichi_permute",30,(64,),(1,2)
        else:
            symbol, count, widths, rounds = "p_pn",24,(64,),(0,1,2,3,6,15,20)
        for width in widths:
            fn = getattr(opt,symbol or f"pqf_qsh{width}")
            fn.argtypes = [C.c_void_p,C.c_int]
            fn.restype = None
            for r in rounds:
                for pattern in (0,1,(1<<width)-1,None):
                    words = ([pattern]*count if pattern is not None else
                             [rng.getrandbits(width) for _ in range(count)])
                    actual = guarded_call(fn,words,width,r)
                    if identity=="hash-24": expected=qsh_model(words,width,r)
                    elif identity=="hash-25": expected=taichi_model(words,r)
                    else:
                        original=getattr(ref,symbol)
                        original.argtypes=[C.c_void_p,C.c_int]
                        original.restype=None
                        expected=guarded_call(original,words,width,r)
                    assert actual==expected,(parameter,"permutation",width,r,pattern)
                    checks += 1
            abi_state = C.create_string_buffer(count*width//8)
            if abi:
                assert abi.pqf_check_abi(C.cast(fn,C.c_void_p),C.addressof(abi_state),
                                       rounds[-1],0,0)==0,(parameter,"ABI",width)
                checks += 1
    if abi:
        for fn, args in functions:
            assert abi.pqf_check_abi(C.cast(fn,C.c_void_p),*args)==0,(parameter,"ABI",fn)
            checks += 1
    return checks


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--released",action="store_true",help="Only after parent sends RELEASE TESTS")
    p.add_argument("--baseline",type=Path,default=BASELINE)
    p.add_argument("--optimized",type=Path,required=True)
    p.add_argument("--harness",type=Path,default=CACHE/"ngcc_kat")
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--abi-library",type=Path)
    args = p.parse_args()
    if not args.released:
        p.error("quiet window: wait for explicit parent RELEASE TESTS before execution")
    if args.output.resolve().is_relative_to(Path("/Users/bytedance/dev")):
        p.error("all test intermediates must stay outside /Users/bytedance/dev")
    if args.output.exists():
        p.error("use a fresh evidence directory")
    args.output.mkdir(parents=True)
    sys.dont_write_bytecode=True
    sys.path.insert(0,str(ROOT/"tools"))
    from benchmark_arm_optimization import kat_command
    config=json.loads((HERE/"implementation.json").read_text())
    identity=config["id"]
    rng=random.Random(0x48415348+int(identity.split("-")[1]))
    abi = C.CDLL(str(args.abi_library.resolve())) if args.abi_library else None
    if abi:
        abi.pqf_check_abi.argtypes=[C.c_void_p]+[C.c_uint64]*4
        abi.pqf_check_abi.restype=C.c_int
    records=[]
    edges=(448,512,896,960,1024,1088,1152,1216,1408,1472,1600,2048,2112)
    lengths=set(range(65))|{448,8192,65536}
    lengths |= {e+d for e in edges for d in (-65,-9,-8,-2,-1,0,1,7,8,9,65)}
    # QSH chunk count N includes two mandatory padding blocks.
    # Hit 1->2, 2->3, 3->4, 4->5 and 8->9 chunk transitions.
    if identity=="hash-24":
        lengths |= {chunks*16*width*32+d for chunks in (1,2,3,4,8)
                    for width in (32,64) for d in
                    (-2*width*32-1,-2*width*32,-width*32-1,-width*32,-width*32+1,0,1)}
    for parameter in config["parameters"]:
        relative=Path(identity)/"lib"/f"lib{parameter}.so"
        paths=[base/relative for base in (args.baseline,args.optimized)]
        hashes={str(path):sha(path) for path in paths}
        libs=[C.CDLL(str(path.resolve())) for path in paths]
        for lib in libs:
            lib.CryptHash.argtypes=[C.c_int,C.c_void_p,C.c_ulonglong,C.c_void_p]
            lib.CryptHash.restype=C.c_int
        checks=primitive_checks(identity,parameter,libs,rng,abi)
        digest_bits=int(parameter.rsplit("-",1)[1])
        transcript=hashlib.sha256()
        for length in sorted(lengths):
            for pattern in (0,255,None):
                data=(bytes([pattern])*((length+7)//8) if pattern is not None
                      else rng.randbytes((length+7)//8))
                outputs=[]
                for lib in libs:
                    msg=C.create_string_buffer(data)
                    guard=b"\xa5"*19
                    buf=C.create_string_buffer(guard+b"\xcc"*(digest_bits//8)+guard,digest_bits//8+38)
                    rc=lib.CryptHash(digest_bits,msg,length,C.byref(buf,19))
                    assert buf.raw[:19]==buf.raw[-19:]==guard,(parameter,length,"digest guard")
                    assert msg.raw==data+b"\0",(parameter,length,"input mutation")
                    outputs.append((rc,buf.raw[19:-19]))
                assert outputs[0]==outputs[1],(parameter,length,pattern,"hash")
                assert outputs[0][0]==0,(parameter,length,"return code")
                transcript.update(outputs[0][1]); checks+=1
        for length in (0,1,7,8,447,448,449,1024,4097):
            data=rng.randbytes((length+7)//8)
            outputs=[]
            for lib in libs:
                size=max(len(data),digest_bits//8)+32
                buf=C.create_string_buffer(size)
                C.memmove(buf,data,len(data))
                rc=lib.CryptHash(digest_bits,buf,length,buf)
                outputs.append((rc,buf.raw[:digest_bits//8]))
            assert outputs[0]==outputs[1],(parameter,length,"alias")
            checks+=1
        # TaiChi constants are read-only; simultaneous calls must match serial.
        if identity=="hash-25":
            def concurrent_hash(_):
                msg=C.create_string_buffer(b"\x37"*56)
                out=C.create_string_buffer(digest_bits//8)
                assert libs[1].CryptHash(digest_bits,msg,448,out)==0
                return out.raw
            expected=concurrent_hash(0)
            with ThreadPoolExecutor(max_workers=2) as pool:
                assert all(x==expected for x in pool.map(concurrent_hash,range(16)))
            checks+=16
        kats={}
        for kind,path in zip(("baseline","optimized"),paths):
            out=args.output/parameter/kind
            out.mkdir(parents=True)
            result=kat_command(out/"recipe-work",identity,parameter,path.resolve(),args.harness.resolve(),out)
            assert result["status"]=="pass",(parameter,kind,"full KAT")
            kats[kind]=result
        assert hashes=={str(path):sha(path) for path in paths},"module changed during test"
        records.append(dict(parameter=parameter,status="pass",checks=checks,full_kat=kats,
                            transcript_sha256=transcript.hexdigest(),module_sha256=hashes))
        (args.output/"differential.json").write_text(json.dumps(
            dict(id=identity,status="in_progress",records=records),indent=2)+"\n")
        print(parameter,"PASS",checks,"full baseline+optimized KAT",flush=True)
    (args.output/"differential.json").write_text(json.dumps(dict(
        id=identity,status="pass",abi_checked=bool(abi),records=records,
        driver_sha256=sha(Path(__file__).resolve())),indent=2)+"\n")


if __name__=="__main__":
    main()
