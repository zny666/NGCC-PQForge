"""Bound draft Alpha256f outputs against scalar hash and integer leaf models."""
import ctypes as CT
import random
import sys
from next_pair import H,R,run,save,sha
from next_cedrus_partial_model import EndPage
from next_cedrus_model import digest
from next_alpha_model import leaf
from next_cedrus_components import LeafInfo
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import Buffer

dest=H/"alpha256f-draft"
headers=R/"vendor/ngcc/sign-04/Implementations/Reference_Implementation/CEDRUSALPHA-256f"
run(dest,"draft-model-link-constants-corrected",["clang","-O2","-std=gnu11","-dynamiclib",
    "-I"+str(headers),"-I"+str(dest),dest/"alpha256f_batch.c",
    H/"alpha_draft_constants.c",*(headers/file for file in (
        "address.c","utils.c","auxfunc.c","hash_sm3.c","thash_sm3_simple.c")),
    R/"vendor/ngcc-opt-aarch64/sign-04/asm/sm3.S",
    "-o",dest/"draft-model.dylib"])
lib=CT.CDLL(str(dest/"draft-model.dylib"))
rng=random.Random(0xA256F0040)
n=32
records=[]
for op in ("prf","thash"):
    fn=getattr(lib,f"alpha256f_{op}_batch")
    fn.argtypes=[CT.c_void_p]*3+[CT.c_uint] if op=="prf" else [CT.c_void_p]*4+[CT.c_uint]
    fn.restype=None
    for count in range(5):
        for repeat in range(8):
            seed=rng.randbytes(n)
            addr=rng.randbytes(32*count)
            value=rng.randbytes(n*count)
            buffers=[EndPage(seed),EndPage(addr),EndPage(value),EndPage(b"\xa5"*(n*count))]
            key,addresses,source,output=buffers
            try:
                args=[output.pointer,key.pointer,addresses.pointer,count] if op=="prf" else [
                    output.pointer,source.pointer,key.pointer,addresses.pointer,count]
                fn(*args)
                expected=b"".join(digest(seed+addr[j*32:(j+1)*32]+(
                    b"" if op=="prf" else value[j*n:(j+1)*n]))[:n] for j in range(count))
                assert output.bytes()==expected
                assert key.bytes()==seed and addresses.bytes()==addr and source.bytes()==value
                records.append(dict(op=op,count=count,repeat=repeat,output=expected.hex()))
            finally:
                for buffer in buffers: buffer.close()
    for count in range(5):
        for alias in ("in_place","cross_lane"):
            for offset in (0,1,7,15):
                seed,addr,value=rng.randbytes(n),rng.randbytes(128),rng.randbytes(5*n)
                key,addresses,source=Buffer(n,seed,offset),Buffer(128,addr,offset),Buffer(5*n,value,offset)
                start=n if alias=="cross_lane" else 0
                pointer=CT.c_void_p(CT.cast(source.pointer,CT.c_void_p).value+start)
                args=[pointer,key.pointer,addresses.pointer,count] if op=="prf" else [
                    pointer,source.pointer,key.pointer,addresses.pointer,count]
                fn(*args)
                expected=b"".join(digest(seed+addr[j*32:(j+1)*32]+(
                    b"" if op=="prf" else value[j*n:(j+1)*n]))[:n] for j in range(count))
                assert source.bytes()==value[:start]+expected+value[start+n*count:]
                assert key.bytes()==seed and addresses.bytes()==addr
                records.append(dict(op=op,count=count,alias=alias,offset=offset,output=expected.hex()))
leaves=[]
fn=lib.wots_gen_leafx1
fn.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_void_p,CT.c_uint32,CT.c_void_p]
fn.restype=None
for case,index in enumerate((0,1,255,256,511,0x12345678,0xffffffff,7)):
    pub,secret=rng.randbytes(n),rng.randbytes(n)
    initial_leaf,initial_pk=rng.randbytes(32),rng.randbytes(32)
    signing=index if case%3 else 0xffffffff
    steps=[(0,17,rng.randrange(18))[case%3] for _ in range(63)]
    initial_sig=b"\xa5"*(n*63)
    expected=leaf(pub,secret,index,signing,steps,initial_leaf,initial_pk,initial_sig)
    public,key=Buffer(n,pub,case),Buffer(n,secret,case)
    step=Buffer(4*63,bytes((CT.c_uint32*63)(*steps)),case)
    signature=Buffer(len(initial_sig),initial_sig,case)
    result=Buffer(n,offset=case)
    info=LeafInfo(CT.cast(signature.pointer,CT.c_void_p),signing,CT.cast(step.pointer,CT.c_void_p),
        (CT.c_uint32*8).from_buffer_copy(initial_leaf),(CT.c_uint32*8).from_buffer_copy(initial_pk))
    fn(result.pointer,key.pointer,public.pointer,index,CT.byref(info))
    assert (result.bytes(),signature.bytes(),bytes(info.leaf_addr),bytes(info.pk_addr))==expected[:4]
    assert key.bytes()==secret and public.bytes()==pub
    assert step.bytes()==bytes((CT.c_uint32*63)(*steps))
    leaves.append(dict(index=index,root=expected[0].hex(),signature=expected[1].hex()))
save(dest/"draft-model-verification.json",dict(status="PASS",full_api_acceptance_pending=True,
    scope="Draft-only ordinary reference scalar functions and independent integer SM3/Alpha leaf model, exact active bytes before inaccessible pages, counts 0..4, guarded aliases and 63-chain leaf outputs.",
    guarded_batch_cases=len(records),full_leaves=len(leaves),records=records,leaves=leaves,
    source_sha256=sha(dest/"alpha256f_batch.c"),constants_sha256=sha(H/"alpha_draft_constants.c"),
    library_sha256=sha(dest/"draft-model.dylib")))
print("ALPHA256F DRAFT MODEL PASS",len(records),len(leaves),flush=True)
