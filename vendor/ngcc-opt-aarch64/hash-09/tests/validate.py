#!/usr/bin/env python3
"""All five owned hash candidates: bit boundaries, overlap and full frozen KAT."""
import argparse
import concurrent.futures
import ctypes
import hashlib
import json
from pathlib import Path
import random
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools"))
from arm_optimization import sha
from benchmark_arm_optimization import kat_command

IDS = ["hash-09", "hash-10", "hash-12", "hash-14", "hash-15"]


def differential(identity, label, baseline, optimized, output):
    config = ROOT / "vendor/ngcc-opt-aarch64" / identity / "glue" / label / "CryptHash_AlgorithmInstance.h"
    bits_out = int(re.search(r"#define\s+DIGEST_BIT_LENGTH\s+(\d+)", config.read_text())[1])
    size = bits_out // 8
    libraries = [ctypes.CDLL(str(path)) for path in (baseline, optimized)]
    functions = [lib.CryptHash for lib in libraries]
    for function in functions:
        function.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_ulonglong, ctypes.c_void_p]
        function.restype = ctypes.c_int
    # All absorbing/finalizing rates, including the one/two-padding-block split.
    boundaries = [64, 128, 512, 576, 768, 832, 960, 1024, 1088,
                  1216, 1472, 1536, 1600, 1728, 2048, 4096, 8192, 65536]
    lengths = sorted(set(range(2049)) | {n + d for n in boundaries for d in range(-9, 10)})
    lengths += [131071, 131072, 131073, 524287, 524288, 524289]
    rng = random.Random(0x4D494448)
    records = []
    for index, bits in enumerate(lengths):
        data = rng.randbytes((bits+7)//8)
        offset = index % 16 + 1
        source = ctypes.create_string_buffer(b"\xa5"*offset + data + b"\x5a"*16)
        before = source.raw
        results = []
        for function in functions:
            out = ctypes.create_string_buffer(b"\xc3"*(offset+size+16))
            rc = function(bits_out, ctypes.byref(source,offset), bits, ctypes.byref(out,offset))
            assert source.raw == before, (label,bits,"input write")
            assert out.raw[:offset] == b"\xc3"*offset
            assert out.raw[offset+size:-1] == b"\xc3"*16, (label,bits,"output guard")
            results.append((rc,out.raw[offset:offset+size]))
        assert results[0] == results[1] and results[0][0] == 0, (label,bits,"digest mismatch")
        records.append({"bits":bits,"offset":offset,"input":data.hex(),
                        "return":results[0][0],"digest":results[0][1].hex()})
    alias_records = []
    for bits in [0,1,7,8,9,447,448,449,511,512,513,1023,1024,1025,2047,2048,2049,8193,65537]:
        data = rng.randbytes((bits+7)//8)
        for delta in [-17,-1,0,1,7,17]:
            start = 64
            end = max(start+len(data),start+delta+size)+64
            original = bytearray(b"\xac"*end)
            original[start:start+len(data)] = data
            results = []
            for function in functions:
                buffer = ctypes.create_string_buffer(bytes(original))
                rc = function(bits_out,ctypes.byref(buffer,start),bits,ctypes.byref(buffer,start+delta))
                # Compare the entire memory image: preserve any reference alias quirks.
                assert buffer.raw[:start+delta] == bytes(original[:start+delta])
                assert buffer.raw[start+delta+size:-1] == bytes(original[start+delta+size:])
                results.append((rc,buffer.raw))
            assert results[0] == results[1], (label,bits,delta,"alias mismatch")
            alias_records.append({"bits":bits,"delta":delta,"input":data.hex(),
                                  "return":results[0][0],"image":results[0][1].hex()})
    api_records = []
    # Retain submission-specific digest argument handling rather than normalizing it.
    for requested in [1,7,8,bits_out-1,bits_out,bits_out+1]:
        results = []
        for function in functions:
            out=ctypes.create_string_buffer(b"\xc3"*512)
            rc=function(requested,b"abc",24,out)
            results.append((rc,out.raw))
        assert results[0] == results[1], (label,requested,"digest argument")
        api_records.append({"requested":requested,"return":results[0][0],"image":results[0][1].hex()})
    for function in functions:
        out=ctypes.create_string_buffer(size+16)
        rc=function(bits_out,None,0,out)
        assert rc == 0
    named_records=[]
    if "xof" in label.lower():
        name="laurus_xof" if identity == "hash-14" else "litchi_xof"
        xofs=[getattr(lib,name) for lib in libraries]
        for f in xofs:
            f.argtypes=[ctypes.c_void_p,ctypes.c_uint64,ctypes.c_void_p,ctypes.c_uint64]
        for input_bits in [0,1,7,448,511,512,513,1023,1024,1025,8193]:
            data=rng.randbytes((input_bits+7)//8)
            for output_bits in [0,1,7,8,511,512,513,1023,1024,1025,1087,1088,1089,2047,2048,2049,4097]:
                size_out=(output_bits+7)//8
                results=[]
                for f in xofs:
                    out=ctypes.create_string_buffer(b"\xc3"*(size_out+32))
                    f(ctypes.byref(out,16),output_bits,data,input_bits)
                    assert out.raw[:16] == b"\xc3"*16
                    assert out.raw[16+size_out:-1] == b"\xc3"*16
                    results.append(out.raw)
                assert results[0] == results[1], (label,input_bits,output_bits,"named XOF")
                named_records.append({"input_bits":input_bits,"output_bits":output_bits,
                                      "input":data.hex(),"image":results[0].hex()})
    streaming_records=[]
    if identity == "hash-09":
        class Context(ctypes.Structure):
            _fields_=[("state",ctypes.c_uint64*32),("buf",ctypes.c_uint8*216),
                      ("buf_len",ctypes.c_size_t),("cfg",ctypes.c_void_p)]
        for lib in libraries:
            lib.eijen_init.argtypes=[ctypes.POINTER(Context),ctypes.c_int]
            lib.eijen_update.argtypes=[ctypes.POINTER(Context),ctypes.c_void_p,ctypes.c_size_t]
            lib.eijen_final.argtypes=[ctypes.POINTER(Context),ctypes.c_void_p]
        for length in [0,1,55,56,119,120,121,151,152,153,183,184,185,199,200,201,215,216,217,4096]:
            data=rng.randbytes(length)
            source=ctypes.create_string_buffer(data)
            for chunk in [1,7,64,120,216,4096]:
                results=[]
                for lib in libraries:
                    ctx=Context()
                    assert lib.eijen_init(ctypes.byref(ctx),bits_out) == 0
                    for offset in range(0,length,chunk):
                        assert lib.eijen_update(ctypes.byref(ctx),ctypes.byref(source,offset),
                                               min(chunk,length-offset)) == 0
                    out=ctypes.create_string_buffer(size)
                    assert lib.eijen_final(ctypes.byref(ctx),out) == 0
                    results.append(out.raw)
                assert results[0] == results[1], (label,length,chunk,"streaming")
                streaming_records.append({"bytes":length,"chunk":chunk,"input":data.hex(),
                                          "digest":results[0].hex()})
    receipt={"schema":1,"id":identity,"parameter":label,"status":"pass",
             "seed":0x4D494448,"baseline_sha256":sha(baseline),"optimized_sha256":sha(optimized),
             "tests":len(records)+len(alias_records)+len(api_records)+2+len(named_records)+len(streaming_records),
             "bit_cases":records,"alias_cases":alias_records,"api_cases":api_records,
             "named_xof_cases":named_records,"streaming_cases":streaming_records}
    output.write_text(json.dumps(receipt)+"\n")
    return receipt["tests"]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--id",action="append",choices=IDS)
    p.add_argument("--baseline",type=Path,required=True)
    p.add_argument("--optimized",type=Path,required=True)
    p.add_argument("--harness",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--workers",type=int,default=1)
    p.add_argument("--differential-only",action="store_true")
    args=p.parse_args()
    if args.output.exists() or args.output.resolve().is_relative_to(Path("/Users/bytedance/dev")):
        p.error("require fresh cache output outside /Users/bytedance/dev")
    args.output.mkdir(parents=True)
    abi_path=args.output/"abi.so"
    abi_source=Path(__file__).with_name("abi.S")
    abi_command=["clang","-dynamiclib","-O2","-march=armv8.4-a+crypto+sha3",
                 str(abi_source),"-o",str(abi_path)]
    with (args.output/"abi-build.log").open("w") as log:
        subprocess.run(abi_command,stdout=log,stderr=subprocess.STDOUT,check=True)
    abi_lib=ctypes.CDLL(str(abi_path))
    abi=abi_lib.pqf_check_abi
    abi.argtypes=[ctypes.c_void_p]*5
    abi.restype=ctypes.c_int
    jobs=[]
    for identity in args.id or IDS:
        config=json.loads((ROOT/"vendor/ngcc-opt-aarch64"/identity/"implementation.json").read_text())
        jobs += [(identity,label) for label in config["parameters"]]

    def validate(job):
        identity,label=job
        folder=args.output/identity/label
        folder.mkdir(parents=True)
        relative=Path(identity)/"lib"/f"lib{label}.so"
        baseline,optimized=args.baseline/relative,args.optimized/relative
        count=differential(identity,label,baseline,optimized,folder/"differential.json")
        lib=ctypes.CDLL(str(optimized))
        state=(ctypes.c_uint64*32)(*range(32))
        constants=(ctypes.c_uint64*32)(*range(32))
        message=(ctypes.c_uint64*16)(*range(16))
        flags=(ctypes.c_uint64*4)(*range(4))
        name={"hash-09":"pqf_eijen","hash-10":"pqf_feilian","hash-12":"pqf_iphe",
              "hash-14":"pqf_f1600","hash-15":"pqf_f1600"}[identity]
        pointers=[state,constants,constants,constants]
        if identity == "hash-10":
            pointers=[state,message,flags,constants]
        assert abi(getattr(lib,name),*pointers) == 0, (label,"AAPCS64 callee-save")
        result={"id":identity,"parameter":label,"status":"pass","differential_tests":count,
                "differential_sha256":sha(folder/"differential.json"),"abi":"pass"}
        if not args.differential_only:
            kat=kat_command(folder/"recipe-work",identity,label,optimized,args.harness,folder)
            assert kat["status"] == "pass", (label,"standard KAT")
            command=list(kat["command"])
            command.insert(1,"--full")
            with (folder/"kat-full.log").open("w") as log:
                rc=subprocess.run(command,cwd=folder/"recipe-work"/identity,
                                  stdout=log,stderr=subprocess.STDOUT).returncode
            assert rc == 0, (label,"full KAT",rc)
            rows=[line.split() for line in (ROOT/"vendor/ngcc"/identity/"kat.sha256").read_text().splitlines()
                  if line.split()[-1].startswith(label+"/")]
            assert len(rows) == 4, (label,"expected all four frozen vector families")
            result["frozen_kat"]=[]
            for expected,mode,name in rows:
                path=folder/"kat-generated"/Path(name).name
                canonical=b"".join(line.rstrip(b"\r \t")+b"\n" for line in path.read_bytes().split(b"\n")
                                   if line.rstrip(b"\r \t"))
                assert mode == "strict" and hashlib.sha256(canonical).hexdigest() == expected, (label,name)
                result["frozen_kat"].append({"path":name,"canonical_sha256":expected,"raw_sha256":sha(path)})
            result.update(kat=kat,full_command=command,full_log_sha256=sha(folder/"kat-full.log"))
        (folder/"result.json").write_text(json.dumps(result,indent=2)+"\n")
        print(f"{identity}/{label}: {count} differential, {len(result.get('frozen_kat',[]))} frozen KAT PASS",flush=True)
        return result

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results=list(pool.map(validate,jobs))
    (args.output/"results.json").write_text(json.dumps({
        "schema":1,"status":"pass","results":results,
        "differential_tests":sum(r["differential_tests"] for r in results),
        "frozen_kat_files":sum(len(r.get("frozen_kat",[])) for r in results),
        "harness_sha256":sha(args.harness),"abi_command":abi_command,
        "abi_source_sha256":sha(abi_source),"abi_module_sha256":sha(abi_path)},indent=2)+"\n")


if __name__ == "__main__":
    main()
