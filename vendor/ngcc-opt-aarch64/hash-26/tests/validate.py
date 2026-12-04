"""CHIME full-state mathematical, alignment, ABI and exact-page gates."""
import argparse
import ctypes as C
import hashlib
import json
import mmap
from pathlib import Path
import random
import sys

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from model import permutation

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--build",type=Path,required=True)
p.add_argument("--abi",type=Path,required=True)
p.add_argument("--output",type=Path,required=True)
a=p.parse_args()
a.output.mkdir(parents=True,exist_ok=False)
probe=C.CDLL(str(a.abi)).pqf_check_abi
probe.argtypes=[C.c_void_p]+[C.c_uint64]*4
probe.restype=C.c_int
libc=C.CDLL(None)
libc.mprotect.argtypes=[C.c_void_p,C.c_size_t,C.c_int]
libc.mprotect.restype=C.c_int
records=[]
for width in (512,1024):
    module=a.build/"modules/hash-26/lib"/f"libCHIME-{width}.so"
    lib=C.CDLL(str(module))
    fn=lib.pqf_chime_permute
    fn.argtypes=[C.c_void_p,C.c_int]
    fn.restype=None
    rng=random.Random(0x4348494d45+width)
    cases=[bytes(192),b"\xff"*192]+[rng.randbytes(192) for _ in range(32)]
    cases.extend((1<<bit).to_bytes(192,"little") for bit in range(1536))
    checks=abis=pages=0
    transcript=hashlib.sha256()
    for data in cases:
        for n in range(21):
            expected=permutation(data,n)
            for offset in range(16):
                prefix=b"\xa5"*(32+offset)
                buf=C.create_string_buffer(prefix+data+b"\x5a"*32,256+offset)
                fn(C.addressof(buf)+32+offset,n)
                assert buf.raw==prefix+expected+b"\x5a"*32,(width,n,offset)
                checks+=1
            transcript.update(expected)
    data=rng.randbytes(192)
    for name in ("p_pn","pqf_chime_permute"):
        fn=getattr(lib,name)
        fn.argtypes=[C.c_void_p,C.c_int]
        fn.restype=None
        for n in (-2147483648,-20,-1,*range(21)):
            expected=permutation(data,n)
            for offset in range(16):
                prefix=b"\xa5"*(32+offset)
                buf=C.create_string_buffer(prefix+data+b"\x5a"*32,256+offset)
                assert probe(fn,C.addressof(buf)+32+offset,n&((1<<64)-1),0,0)==0
                assert buf.raw==prefix+expected+b"\x5a"*32
                abis+=1
            for end in (False,True):
                memory=mmap.mmap(-1,3*mmap.PAGESIZE,prot=3)
                view=(C.c_ubyte*(3*mmap.PAGESIZE)).from_buffer(memory)
                base=C.addressof(view)
                assert libc.mprotect(base,mmap.PAGESIZE,0)==0
                assert libc.mprotect(base+2*mmap.PAGESIZE,mmap.PAGESIZE,0)==0
                ptr=base+(2*mmap.PAGESIZE-192 if end else mmap.PAGESIZE)
                C.memmove(ptr,data,192)
                fn(ptr,n)
                assert C.string_at(ptr,192)==expected
                assert libc.mprotect(base,3*mmap.PAGESIZE,3)==0
                del view
                memory.close()
                pages+=1
        for n in (-2147483648,-1,0):
            assert probe(fn,0,n&((1<<64)-1),0,0)==0
            abis+=1
    records.append({"parameter":f"CHIME-{width}","status":"pass","checks":checks,
                    "abi_checks":abis,"page_checks":pages,
                    "transcript_sha256":transcript.hexdigest(),
                    "module_sha256":hashlib.sha256(module.read_bytes()).hexdigest()})
    print(width,"math/ABI/pages PASS",checks,abis,pages,flush=True)
(a.output/"results.json").write_text(json.dumps({"status":"pass","records":records,
    "validator_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "model_sha256":hashlib.sha256((HERE/"model.py").read_bytes()).hexdigest()},indent=2)+"\n")
