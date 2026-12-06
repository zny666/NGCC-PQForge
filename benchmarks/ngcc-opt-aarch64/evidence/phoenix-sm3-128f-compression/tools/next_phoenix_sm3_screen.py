"""Exact Phoenix SM3 refinement screen; all native work shares four slots."""
from next_pair import H,R,C,PY,budget,run,save,sha
import ctypes as CT
import json
from pathlib import Path
import random
import shutil
import sys
from next_cedrus_model import compress,digest
from next_guarded_region import EndRegion
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import Buffer

P="Phoenix-SM3-128f"
REF=R/"vendor/ngcc/sign-19/Implementations and Test_Vectors/Implementations/Reference_Implementation"/P
SCREEN=H/"phoenix-sm3-128f-screen-01"

def refined():
    text=(REF/"sm3_drng.c").read_text()
    start=text.index("static size_t crypto_hashblocks_sm3(")
    end=text.index("\nvoid sm3_inc_init(",start)
    body="""#if SPX_N != 16
#error "This refinement is validated for Phoenix-SM3-128f only"
#endif
extern void pqf_sm3_compress(uint32_t *, const uint8_t *, unsigned long long);

static size_t crypto_hashblocks_sm3(uint8_t *statebytes,
                                    const uint8_t *in, size_t inlen) {
    uint32_t words[8];
    for (size_t i = 0; i < 8; ++i)
        words[i] = load_bigendian_32(statebytes + 4 * i);
    pqf_sm3_compress(words, in, inlen / 64);
    for (size_t i = 0; i < 8; ++i)
        store_bigendian_32(statebytes + 4 * i, words[i]);
    return inlen % 64;
}
"""
    return text[:start]+body+text[end:]

def setup():
    SCREEN.mkdir()
    overlay=SCREEN/"vendor/ngcc-opt-aarch64"
    shutil.copytree(R/"vendor/ngcc-opt-aarch64/_shared/sm3",overlay/"_shared/sm3")
    (overlay/"sign-19/asm").mkdir(parents=True)
    shutil.copy2(R/"vendor/ngcc-opt-aarch64/sign-19/asm/sm3.S",overlay/"sign-19/asm/sm3.S")
    (SCREEN/"candidate.c").write_text(refined())
    shutil.copy2(REF/"sm3_drng.c",SCREEN/"reference.c")
    shutil.copy2(__file__,SCREEN/"screen-helper.py")
    flags=["clang","-O2","-std=gnu11","-fwrapv","-DPARAMS=phoenix-sm3-128f","-I"+str(REF)]
    for side in ("reference","candidate"):
        run(SCREEN,side+"-compile",[*flags,"-dynamiclib",SCREEN/(side+".c"),
            *([overlay/"sign-19/asm/sm3.S"] if side=="candidate" else []),
            "-o",SCREEN/(side+".dylib")])
    run(SCREEN,"abi-compile",["clang","-dynamiclib",C/"abi8.S","-o",SCREEN/"abi.dylib"])
    run(SCREEN,"native-sanitized-compile",[*flags,"-fsanitize=address,undefined","-fno-sanitize-recover=all",
        H/"next_phoenix_sm3_native.c",SCREEN/"candidate.c",overlay/"sign-19/asm/sm3.S",
        "-o",SCREEN/"sanitized"])
    run(SCREEN,"native-sanitized",[SCREEN/"sanitized"])
    # This Python process acquires its own single native slot for ctypes calls.
    run(SCREEN,"integer-screen",[PY,"-B",__file__,"worker"])
    save(SCREEN/"source-receipt.json",dict(status="PASS",source_sha256=sha(SCREEN/"candidate.c"),
        reference_sha256=sha(SCREEN/"reference.c"),helper_sha256=sha(__file__),
        shared={str(p.relative_to(overlay)):sha(p) for p in overlay.rglob("*") if p.is_file()}))

def bind(path):
    d=CT.CDLL(str(path))
    for name,args in {
        "sm3":[CT.c_void_p,CT.c_void_p,CT.c_size_t],
        "sm3_inc_init":[CT.c_void_p],
        "sm3_inc_blocks":[CT.c_void_p,CT.c_void_p,CT.c_size_t],
        "sm3_inc_finalize":[CT.c_void_p,CT.c_void_p,CT.c_void_p,CT.c_size_t],
        "mgf1_sm3":[CT.c_void_p,CT.c_ulong,CT.c_void_p,CT.c_ulong]}.items():
        fn=getattr(d,name);fn.argtypes=args;fn.restype=None
    return d

def checks(reference,candidate,abi_path):
    libs=[bind(reference),bind(candidate)]
    trampoline=CT.CDLL(str(abi_path)).pqf_check_abi
    trampoline.argtypes=[CT.c_void_p]*9;trampoline.restype=CT.c_int
    rng=random.Random(0x504858534D33)
    checks_count=0
    lengths=sorted(set(range(17))|{31,32,55,56,63,64,65,119,120,127,128,129,255,256,257,1023,1024,4096})
    for length in lengths:
        message=rng.randbytes(length);expected=digest(message)
        for d in libs:
            src,out=EndRegion(message),EndRegion(b"\xa5"*32)
            try:
                assert trampoline(CT.cast(d.sm3,CT.c_void_p),out.pointer,src.pointer,CT.c_void_p(length),*([None]*5))==0
                assert out.bytes()==expected and src.bytes()==message
                checks_count+=1
            finally:src.close();out.close()
            for delta in (-7,0,7):
                start=32+max(0,-delta);destination=start+delta
                storage=(CT.c_ubyte*(max(start+length,destination+32)+32))()
                address=CT.addressof(storage);CT.memmove(address+start,message,length)
                before=bytearray(bytes(storage));before[destination:destination+32]=expected
                d.sm3(address+destination,address+start,length)
                assert bytes(storage)==before;checks_count+=1
        # Check complete 40-byte state, including the big-endian byte counter.
        for blocks in sorted({0,length//64}):
            results=[]
            for d in libs:
                state=Buffer(40,offset=length%16);src=Buffer(length,message,length%16)
                d.sm3_inc_init(state.pointer)
                expected_state=bytes.fromhex("7380166f4914b2b9172442d7da8a0600a96f30bc163138aae38dee4db0fb0e4e")
                words=[int.from_bytes(expected_state[i:i+4],"big") for i in range(0,32,4)]
                for block in range(blocks):words=compress(words,message[64*block:64*(block+1)])
                d.sm3_inc_blocks(state.pointer,src.pointer,blocks)
                assert state.bytes()==b"".join(v.to_bytes(4,"big") for v in words)+(64*blocks).to_bytes(8,"big")
                tail=Buffer(length-64*blocks,message[64*blocks:],length%16);out=Buffer(32,offset=length%16)
                d.sm3_inc_finalize(out.pointer,state.pointer,tail.pointer,tail.size)
                assert out.bytes()==expected and src.bytes()==message and tail.bytes()==message[64*blocks:]
                results.append(state.bytes());checks_count+=2
            assert results[0]==results[1]
        for outlen in (0,1,31,32,33,65,129):
            expected=b"".join(digest(message+i.to_bytes(4,"big")) for i in range((outlen+31)//32))[:outlen]
            for d in libs:
                src,out=EndRegion(message),EndRegion(b"\xa5"*outlen)
                try:
                    d.mgf1_sm3(out.pointer,outlen,src.pointer,length)
                    assert out.bytes()==expected and src.bytes()==message;checks_count+=1
                finally:src.close();out.close()
    # Raw compressor: arbitrary initial state, unaligned input and state, exact pages.
    d=libs[1];kernel=d.pqf_sm3_compress
    kernel.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_ulonglong];kernel.restype=None
    for case in range(192):
        count=case%5;initial=[rng.getrandbits(32) for _ in range(8)]
        message=rng.randbytes(count*64);expected=initial
        for block in range(count):expected=compress(expected,message[64*block:64*(block+1)])
        state=Buffer(32,bytes((CT.c_uint32*8)(*initial)),case%16)
        src=EndRegion(message)
        try:
            assert trampoline(CT.cast(kernel,CT.c_void_p),state.pointer,src.pointer,CT.c_void_p(count),*([None]*5))==0
            assert list((CT.c_uint32*8).from_buffer_copy(state.bytes()))==expected and src.bytes()==message
            checks_count+=1
        finally:src.close()
    return dict(status="PASS",integer_checks=checks_count,lengths=lengths,raw_compression_cases=192,
        incremental_state_bytes=40,mgf1_counter_starts_at=0,api_alias_deltas=[-7,0,7],
        callee_saved_abi=True,page_guards=True,
        limitations="Bounded integer model; assembly itself is not sanitizer instrumented.",
        libraries=[dict(path=str(p),sha256=sha(p)) for p in (reference,candidate)])

if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else:
        assert sys.argv[1]=="worker"
        with budget.slot():
            result=checks(SCREEN/"reference.dylib",SCREEN/"candidate.dylib",SCREEN/"abi.dylib")
        save(SCREEN/"integer-screen.json",result)
        print("PHOENIX SM3 SCREEN PASS",result["integer_checks"],flush=True)
