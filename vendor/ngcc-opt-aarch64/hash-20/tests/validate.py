"""Mozi independent model, public API, ABI, overlap and guard-page gates."""
import argparse
import ctypes as C
import importlib.util
import json
import mmap
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from model import RCON, validate

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--build",type=Path,required=True)
p.add_argument("--output",type=Path,required=True)
p.add_argument("--abi",type=Path,required=True)
a = p.parse_args()
a.output.mkdir(parents=True,exist_ok=False)
spec = importlib.util.spec_from_file_location("differential",HERE.parent/"test_differential.py")
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)
probe = C.CDLL(str(a.abi)).pqf_check_abi
probe.argtypes = [C.c_void_p]*9
probe.restype = C.c_int
libc = C.CDLL(None)
libc.mprotect.argtypes = [C.c_void_p,C.c_size_t,C.c_int]
libc.mprotect.restype = C.c_int
constants = (C.c_uint64*24)(*RCON)
records = []
config = json.loads((HERE.parent/"implementation.json").read_text())
for label in config["parameters"]:
    out = a.output/label
    out.mkdir()
    module = a.build/"modules/hash-20/lib"/f"lib{label}.so"
    result = t.run("hash-20",label,module,out)
    result["model"] = validate(module)
    lib = C.CDLL(str(module))
    before = C.CDLL(str(t.BASELINE/"hash-20/lib"/f"lib{label}.so"))
    functions = [t.bind(x,"CryptHash",[C.c_int,C.c_void_p,C.c_ulonglong,C.c_void_p]) for x in (before,lib)]
    core = t.bind(lib,"pqf_mozi",[C.c_void_p,C.c_int,C.c_void_p])
    refcore = t.bind(before,"permutation",[C.c_void_p,C.c_int])
    state = (C.c_ubyte*256)()
    abis = pages = contracts = 0
    for n in range(25):
        assert probe(core,state,C.c_void_p(n),constants,None,None,None,None,None) == 0,(label,n,"ABI")
        abis += 1
        for end in (False,True):
            memory = mmap.mmap(-1,3*mmap.PAGESIZE,prot=3)
            view = (C.c_ubyte*(3*mmap.PAGESIZE)).from_buffer(memory)
            address = C.addressof(view)
            assert libc.mprotect(address,mmap.PAGESIZE,0) == 0
            assert libc.mprotect(address+2*mmap.PAGESIZE,mmap.PAGESIZE,0) == 0
            ptr = address+(2*mmap.PAGESIZE-256 if end else mmap.PAGESIZE)
            data = bytes((i*17+n)&255 for i in range(256))
            expected,ep = t.guarded(data,0)
            refcore(ep,n)
            C.memmove(ptr,data,256)
            core(ptr,n,constants)
            assert C.string_at(ptr,256) == t.check_guard(expected,0,256),(label,n,"page")
            assert libc.mprotect(address,3*mmap.PAGESIZE,3) == 0
            del view
            memory.close()
            pages += 1
    width = int(label.split("-")[-1])
    rate = 160 if label.startswith("MOZI-384") else 128 if label.startswith("MOZI-512") else 152 if width == 768 else 120
    widths = (0,1,7,8,255,256,257,511,512,513,1024,2048,rate*8-1,rate*8,rate*8+1,rate*16+1) if "XOF" in label else (width,)
    for bits in (0,1,7,448,rate*8-1,rate*8,rate*8+1,rate*16+1,32769):
        data = bytes((i*19+bits)&255 for i in range((bits+7)//8))
        for outbits in widths:
            size = (outbits+7)//8
            msg,mp = t.guarded(data,7)
            original = bytes(msg)
            outputs = []
            for fn in functions:
                buf,ptr = t.guarded(b"\x6d"*size,15)
                rc = fn(outbits,mp,bits,ptr)
                outputs.append((rc,t.check_guard(buf,15,size)))
            assert outputs[0] == outputs[1],(label,bits,outbits,"width")
            assert bytes(msg) == original
            contracts += 1
            expected = outputs[0]
            for delta in (-17,0,1,17):
                start = 64
                dst = start+delta
                buf = (C.c_ubyte*(max(start+len(data),dst+size)+32))()
                C.memset(buf,0xa5,len(buf))
                C.memmove(C.addressof(buf)+start,data,len(data))
                want = bytearray(bytes(buf))
                want[dst:dst+size] = expected[1]
                rc = functions[1](outbits,C.addressof(buf)+start,bits,C.addressof(buf)+dst)
                assert (rc,bytes(buf)) == (expected[0],bytes(want)),(label,bits,outbits,delta,"overlap")
                contracts += 1
        digest = (C.c_ubyte*((width+7)//8))()
        assert probe(lib.CryptHash,C.c_void_p(width),mp,C.c_void_p(bits),digest,None,None,None,None) == 0
        abis += 1
    result.update(abi_checks=abis,page_checks=pages,api_contract_checks=contracts)
    records.append(result)
    print(label,"model/API/primitive/ABI/pages/overlap PASS",flush=True)
(a.output/"results.json").write_text(json.dumps({
    "status":"pass","results":records,"validator_sha256":t.sha(Path(__file__)),
    "model_sha256":t.sha(HERE/"model.py")},indent=2)+"\n")
