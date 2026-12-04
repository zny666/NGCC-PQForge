"""Independent full-state, bulk absorption, ABI and exact-page gates."""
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
from model import absorb,permute

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--build",type=Path,required=True)
p.add_argument("--abi",type=Path,required=True)
p.add_argument("--output",type=Path,required=True)
a=p.parse_args()
a.output.mkdir(parents=True,exist_ok=False)
probe=C.CDLL(str(a.abi)).pqf_check_abi
probe.argtypes=[C.c_void_p]*9
probe.restype=C.c_int
libc=C.CDLL(None)
libc.mprotect.argtypes=[C.c_void_p,C.c_size_t,C.c_int]
libc.mprotect.restype=C.c_int


class Pages:
    def __init__(self,data,end):
        assert len(data)<=mmap.PAGESIZE
        self.mem=mmap.mmap(-1,3*mmap.PAGESIZE,prot=3)
        self.view=(C.c_ubyte*(3*mmap.PAGESIZE)).from_buffer(self.mem)
        self.base=C.addressof(self.view)
        C.memset(self.base,0xa5,3*mmap.PAGESIZE)
        self.ptr=self.base+(2*mmap.PAGESIZE-len(data) if end else mmap.PAGESIZE)
        C.memmove(self.ptr,data,len(data))
        self.length=len(data)
        self.initial=C.string_at(self.base+mmap.PAGESIZE,mmap.PAGESIZE)
        assert libc.mprotect(self.base,mmap.PAGESIZE,0)==0
        assert libc.mprotect(self.base+2*mmap.PAGESIZE,mmap.PAGESIZE,0)==0

    def check(self,data):
        want=bytearray(self.initial)
        start=self.ptr-self.base-mmap.PAGESIZE
        want[start:start+self.length]=data
        assert C.string_at(self.base+mmap.PAGESIZE,mmap.PAGESIZE)==bytes(want)

    def close(self):
        assert libc.mprotect(self.base,3*mmap.PAGESIZE,3)==0
        del self.view
        self.mem.close()


config=json.loads((HERE.parent/"implementation.json").read_text())
rng=random.Random(0x4d4547415232)
records=[]
for label in config["parameters"]:
    module=a.build/"modules/hash-18/lib"/f"lib{label}.so"
    lib=C.CDLL(str(module))
    checks=pages=abis=0
    transcript=hashlib.sha256()
    for name in ("permutation","permute2048_scalar","pqf_megascon_permute"):
        core=getattr(lib,name)
        core.argtypes=[C.c_void_p,C.c_uint]
        core.restype=None
        for n in (0,1,2,3,14,15,16,17,18,31,32,63,64,65):
            for offset in range(16):
                data=rng.randbytes(256)
                expected=permute(data,n)
                prefix=b"\xa5"*(32+offset)
                raw=C.create_string_buffer(prefix+data+b"\xa5"*32,320+offset)
                assert probe(core,C.c_void_p(C.addressof(raw)+32+offset),C.c_void_p(n),None,None,None,None,None,None)==0
                assert raw.raw==prefix+expected+b"\xa5"*32
                transcript.update(expected)
                checks+=1
                abis+=1
            for end in (False,True):
                state=Pages(data,end)
                core(state.ptr,n)
                state.check(expected)
                state.close()
                pages+=1
    bulk=lib.pqf_megascon_absorb15
    bulk.argtypes=[C.c_void_p,C.c_void_p,C.c_ulonglong,C.c_uint]
    bulk.restype=None
    assert probe(bulk,None,None,None,C.c_void_p(128),None,None,None,None)==0
    abis+=1
    for rate in (128,160):
        for blocks in (0,1,2,3,4,5,8,17):
            data=rng.randbytes(256)
            message=rng.randbytes(rate*blocks)
            expected=absorb(data,message,blocks,rate)
            for end in (False,True):
                state=Pages(data,end)
                source=Pages(message,end)
                assert probe(bulk,C.c_void_p(state.ptr),C.c_void_p(source.ptr),C.c_void_p(blocks),C.c_void_p(rate),None,None,None,None)==0
                state.check(expected)
                source.check(message)
                state.close()
                source.close()
                transcript.update(expected)
                checks+=1
                pages+=1
                abis+=1
    records.append({"parameter":label,"status":"pass","checks":checks,"pages":pages,
                    "abi_checks":abis,"transcript_sha256":transcript.hexdigest(),
                    "module_sha256":hashlib.sha256(module.read_bytes()).hexdigest()})
    print(label,"full-state/bulk/ABI/pages PASS",checks,pages,abis,flush=True)
(a.output/"results.json").write_text(json.dumps({"status":"pass","records":records,
    "model_sha256":hashlib.sha256((HERE/"model.py").read_bytes()).hexdigest(),
    "validator_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2)+"\n")
