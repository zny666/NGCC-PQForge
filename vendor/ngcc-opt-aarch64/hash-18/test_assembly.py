#!/usr/bin/env python3
"""Megascon permutation, bit padding, XOF and alias differential checks."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import random


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--baseline", type=Path, required=True)
    p.add_argument("--optimized", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    config = json.loads((Path(__file__).parent / "implementation.json").read_text())
    rng, records = random.Random(0x4d45474153434f4e), []
    lengths = sorted(set(range(257)) | {edge + delta for edge in
        (960, 1024, 1216, 1280, 2048, 4096, 8192) for delta in (-9,-8,-1,0,1,7,8,9)})
    for parameter in config["parameters"]:
        relative = Path("hash-18/lib") / f"lib{parameter}.so"
        paths = [root / relative for root in (args.baseline, args.optimized)]
        libs = [C.CDLL(str(path)) for path in paths]
        for lib in libs:
            lib.CryptHash.argtypes = [C.c_int, C.c_void_p, C.c_ulonglong, C.c_void_p]
            lib.CryptHash.restype = C.c_int
            lib.permutation.argtypes = [C.c_void_p, C.c_uint]
        checks = 0
        transcript = hashlib.sha256()
        for rounds in (0,1,2,15,16,17,31,64):
            for _ in range(32):
                data = rng.randbytes(256)
                outputs = []
                for lib in libs:
                    state = C.create_string_buffer(b"\xa5"*16 + data + b"\xa5"*16, 288)
                    lib.permutation(C.byref(state,16), rounds)
                    assert state.raw[:16] == state.raw[-16:] == b"\xa5"*16
                    outputs.append(state.raw)
                assert outputs[0] == outputs[1], (parameter, rounds, "permutation")
                checks += 1
        bits = int(parameter.split("-")[-1])
        for length in lengths:
            for pattern in (0,255,None):
                data = (bytes([pattern])*(length//8+1) if pattern is not None
                        else rng.randbytes(length//8+1))
                outputs = []
                for lib in libs:
                    msg = C.create_string_buffer(data)
                    out = C.create_string_buffer(b"\xa5"*((bits+7)//8+32),
                                                 (bits+7)//8+32)
                    rc = lib.CryptHash(bits,msg,length,C.byref(out,16))
                    assert out.raw[:16] == out.raw[-16:] == b"\xa5"*16
                    assert msg.raw == data+b"\0"
                    outputs.append((rc,out.raw[16:-16]))
                assert outputs[0] == outputs[1], (parameter, length, pattern)
                transcript.update(outputs[0][1]); checks += 1
        for length in (0,1,7,8,56*8,1024,1280,4097):
            data = rng.randbytes((length+7)//8)
            for output_bits in ((1,7,8,13,255,256,1023,2048,4097)
                                if "XOF" in parameter else (bits,)):
                outputs = []
                for lib in libs:
                    size = max(len(data), (output_bits+7)//8)+32
                    buf = C.create_string_buffer(size)
                    C.memmove(buf,data,len(data))
                    rc = lib.CryptHash(output_bits,buf,length,buf)
                    outputs.append((rc,buf.raw[:(output_bits+7)//8]))
                assert outputs[0] == outputs[1], (parameter,length,output_bits,"alias")
                checks += 1
        records.append({"parameter":parameter, "status":"pass", "checks":checks,
                        "transcript_sha256":transcript.hexdigest(),
                        "module_sha256": {str(path):hashlib.sha256(path.read_bytes()).hexdigest()
                                          for path in paths}})
        print(parameter, "PASS", checks, flush=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"status":"pass","records":records,
        "checks":sum(r["checks"] for r in records)}, indent=2)+"\n")


if __name__ == "__main__":
    main()
