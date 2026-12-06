"""Verify Alpha384f draft outputs, guard pages, aliasing and captured leaves."""
import ctypes as CT
import random
import sys
from next_pair import H,R,run,save,sha
from next_cedrus_partial_model import EndPage
from next_cedrus384_model import xof
from next_alpha384_model import leaf
from next_cedrus_components import LeafInfo
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import Buffer

dest=H/(sys.argv[1] if len(sys.argv)>1 else "alpha384f-draft")
assert dest.name in ("alpha384f-draft","alpha384f-prefix-draft")
headers=R/"vendor/ngcc/sign-04/Implementations/Reference_Implementation/CEDRUSALPHA-384f"
run(dest,"draft-model-link",["clang","-O2","-std=gnu11","-dynamiclib",
    "-DALPHA384_TEST_HOOKS","-I"+str(headers),"-I"+str(dest),
    dest/"alpha384f_batch.c",H/"alpha_draft_constants.c",*(headers/f for f in (
        "address.c","utils.c","auxfunc.c","hash_sm3.c","thash_sm3_simple.c")),
    R/"vendor/ngcc-opt-aarch64/sign-04/asm/sm3.S","-o",dest/"draft-model.dylib"])
lib=CT.CDLL(str(dest/"draft-model.dylib"))
rng=random.Random(0xA384F0042)
n=48
records=[]
for op in ("prf","thash"):
    fn=getattr(lib,f"alpha384f_{op}_batch")
    fn.argtypes=[CT.c_void_p]*3+[CT.c_uint] if op=="prf" else [CT.c_void_p]*4+[CT.c_uint]
    fn.restype=None
    for count in range(5):
        for repeat in range(8):
            seed,addr,value=rng.randbytes(n),rng.randbytes(32*count),rng.randbytes(n*count)
            buffers=[EndPage(seed),EndPage(addr),EndPage(value),EndPage(b"\xa5"*(n*count))]
            key,addresses,source,output=buffers
            try:
                args=[output.pointer,key.pointer,addresses.pointer,count] if op=="prf" else [
                    output.pointer,source.pointer,key.pointer,addresses.pointer,count]
                fn(*args)
                expected=b"".join(xof(seed+addr[j*32:(j+1)*32]+(
                    b"" if op=="prf" else value[j*n:(j+1)*n])) for j in range(count))
                assert output.bytes()==expected
                assert key.bytes()==seed and addresses.bytes()==addr and source.bytes()==value
                records.append(dict(op=op,count=count,repeat=repeat,output=expected.hex()))
            finally:
                for b in buffers: b.close()
    for count in range(5):
        for alias in ("in_place","cross_lane"):
            for offset in (0,1,7,15):
                seed,addr,value=rng.randbytes(n),rng.randbytes(128),rng.randbytes(5*n)
                key,addresses,source=Buffer(n,seed,offset),Buffer(128,addr,offset),Buffer(5*n,value,offset)
                start=n if alias=="cross_lane" else 0
                output=CT.c_void_p(CT.cast(source.pointer,CT.c_void_p).value+start)
                args=[output,key.pointer,addresses.pointer,count] if op=="prf" else [
                    output,source.pointer,key.pointer,addresses.pointer,count]
                fn(*args)
                expected=b"".join(xof(seed+addr[j*32:(j+1)*32]+(
                    b"" if op=="prf" else value[j*n:(j+1)*n])) for j in range(count))
                assert source.bytes()==value[:start]+expected+value[start+n*count:]
                assert key.bytes()==seed and addresses.bytes()==addr
                records.append(dict(op=op,count=count,alias=alias,offset=offset,output=expected.hex()))
captures=[]
fn=lib.alpha384f_leaf_capture
fn.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_void_p,CT.c_uint32,CT.c_void_p,CT.c_void_p]
fn.restype=None
limits=[28]*19+[29]*61
for case,index in enumerate((0,1,255,256,511,0x12345678,0xffffffff,7)):
    pub,secret=rng.randbytes(n),rng.randbytes(n)
    initial_leaf,initial_pk=rng.randbytes(32),rng.randbytes(32)
    signing=index if case%3 else 0xffffffff
    steps=[(0,top,rng.randrange(top+1))[case%3] for top in limits]
    initial_sig=b"\xa5"*(n*80)
    expected=leaf(pub,secret,index,signing,steps,initial_leaf,initial_pk,initial_sig)
    public,key=Buffer(n,pub,case),Buffer(n,secret,case)
    step=Buffer(4*80,bytes((CT.c_uint32*80)(*steps)),case)
    signature=Buffer(len(initial_sig),initial_sig,case)
    result,endpoints=Buffer(n,offset=case),Buffer(len(initial_sig),offset=case)
    info=LeafInfo(CT.cast(signature.pointer,CT.c_void_p),signing,CT.cast(step.pointer,CT.c_void_p),
        (CT.c_uint32*8).from_buffer_copy(initial_leaf),(CT.c_uint32*8).from_buffer_copy(initial_pk))
    fn(result.pointer,key.pointer,public.pointer,index,CT.byref(info),endpoints.pointer)
    assert (result.bytes(),signature.bytes(),bytes(info.leaf_addr),bytes(info.pk_addr),endpoints.bytes())==expected
    assert public.bytes()==pub and key.bytes()==secret and step.bytes()==bytes((CT.c_uint32*80)(*steps))
    captures.append(dict(index=index,root=expected[0].hex(),endpoints=expected[4].hex()))
save(dest/"draft-model-verification.json",dict(status="PASS",full_api_acceptance_pending=True,
    scope="Independent integer SM3 counter XOF versus reference scalar and draft; exact active extents at inaccessible page, counts 0..4, guarded aliases; 80 reversed-chain leaves with all endpoints and final addresses.",
    guarded_batch_cases=len(records),captured_leaves=len(captures),records=records,captures=captures,
    source_sha256=sha(dest/"alpha384f_batch.c"),constants_sha256=sha(H/"alpha_draft_constants.c"),
    library_sha256=sha(dest/"draft-model.dylib")))
print("ALPHA384F DRAFT MODEL PASS",len(records),len(captures),flush=True)
