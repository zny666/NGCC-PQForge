"""Native draft permutation and fused entry tests with independent Keccak outputs."""
import ctypes as CT
import json
import random
import sys
from next_pair import H,save,sha
from next_phoenix_rename_model import oracle,RC
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import Buffer

root=H/"phoenix-rename-draft"
lib=CT.CDLL(str(root/"draft.dylib"))
trampoline=lib.pqf_check_abi
trampoline.argtypes,trampoline.restype=[CT.c_void_p]*9,CT.c_int
constants=b"".join(v.to_bytes(8,"little") for v in RC)
model=json.loads((root/"integer-model.json").read_text())
assert model["status"]=="PASS" and model["assembly_sha256"]==sha(root/"keccak.S")
kernel=lib.pqf_phoenix_keccak
kernel.argtypes,kernel.restype=[CT.c_void_p]*2,None
for index,record in enumerate(model["records"]):
    state=Buffer(200,b"".join(v.to_bytes(8,"little") for v in record["input"]),index%16)
    rc=Buffer(192,constants,index%16)
    assert trampoline(CT.cast(kernel,CT.c_void_p),state.pointer,rc.pointer,*([None]*6))==0
    assert state.bytes()==b"".join(v.to_bytes(8,"little") for v in record["output"])
    assert rc.bytes()==constants
rng=random.Random(0x34F05ED)
fused=[]
for n in (16,24,32,48):
    entries=[(f"pqf_phoenix_thash{n}_1",n,False),
             (f"pqf_phoenix_prf{n}",n,True)]
    if n!=48: entries.append((f"pqf_phoenix_thash{n}_2",2*n,False))
    for symbol,length,raw in entries:
        fn=getattr(lib,symbol)
        fn.argtypes,fn.restype=[CT.c_void_p]*5,None
        for offset in (0,1,7,15):
            for alias in ("distinct","in_place","shifted"):
                prefix=rng.randbytes(n if raw else 200)
                address=rng.randbytes(32)
                message=rng.randbytes(length)
                initial=[int.from_bytes(prefix[i:i+8],"little") for i in range(0,len(prefix),8)]
                if raw: initial+=[0]*(25-len(initial))
                absorbed=address+message
                for i in range(0,len(absorbed),8):
                    initial[n//8+i//8]^=int.from_bytes(absorbed[i:i+8],"little")
                initial[(n+32+length)//8]^=0x1f
                initial[16]^=1<<63
                expected=b"".join(v.to_bytes(8,"little") for v in oracle(initial))[:n]
                source=Buffer(length+16,message+b"\xa5"*16,offset)
                seed=Buffer(len(prefix),prefix,offset)
                addr=Buffer(32,address,offset)
                rc=Buffer(192,constants,offset)
                out=Buffer(n,offset=offset) if alias=="distinct" else source
                shift=8 if alias=="shifted" else 0
                pointer=CT.cast(CT.byref(out.storage,out.offset+shift),CT.c_void_p)
                before=out.bytes()
                assert trampoline(CT.cast(fn,CT.c_void_p),pointer,source.pointer,
                    seed.pointer,addr.pointer,rc.pointer,*([None]*3))==0
                assert out.bytes()==before[:shift]+expected+before[shift+n:]
                assert seed.bytes()==prefix and addr.bytes()==address and rc.bytes()==constants
                if alias=="distinct": assert source.bytes()==message+b"\xa5"*16
                fused.append(dict(symbol=symbol,offset=offset,alias=alias,output=expected.hex()))
report=dict(status="PASS",permutation_cases=len(model["records"]),fused_cases=len(fused),
    fused_records=fused,assembly_sha256=sha(root/"keccak.S"),
    library_sha256=sha(root/"draft.dylib"),model_receipt_sha256=sha(root/"integer-model.json"),
    all_abi_checks_passed=True,
    scope="Native unrolled permutation and all 11 fused entry points against independent Keccak. Unaligned offsets, input/output aliases, shifted aliases, seed/address/constant immutability and sentinel guards.",
    limitations="Draft component validation; no sanitizer claim. Full modules/API/KAT, parent/main rebuilds and same-batch timing still required.")
save(root/"native-model.json",report)
print("RENAMED KECCAK NATIVE PASS",report["permutation_cases"],report["fused_cases"],flush=True)
