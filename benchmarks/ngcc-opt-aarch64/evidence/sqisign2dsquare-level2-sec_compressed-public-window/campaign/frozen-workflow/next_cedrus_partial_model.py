"""Independent draft-only proof; does not replace ordinary full API gates."""
import ctypes as CT
import json
import mmap
import random
import re
import sys
from next_pair import H,R,run,save,sha
from next_cedrus_model import digest,leaf
from next_cedrus_components import LeafInfo
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import Buffer

class EndPage:
    """Place exactly the active bytes immediately before an inaccessible page."""
    def __init__(self,data):
        self.data=data
        self.page=mmap.PAGESIZE
        self.mapping=mmap.mmap(-1,2*self.page,prot=mmap.PROT_READ|mmap.PROT_WRITE)
        self.anchor=CT.c_char.from_buffer(self.mapping)
        self.base=CT.addressof(self.anchor)
        self.libc=CT.CDLL(None)
        self.libc.mprotect.argtypes=[CT.c_void_p,CT.c_size_t,CT.c_int]
        self.libc.mprotect.restype=CT.c_int
        assert self.libc.mprotect(self.base+self.page,self.page,0)==0
        self.pointer=CT.c_void_p(self.base+self.page-len(data))
        if data: CT.memmove(self.pointer,data,len(data))
    def bytes(self):
        return CT.string_at(self.pointer,len(self.data))
    def close(self):
        assert self.libc.mprotect(self.base+self.page,self.page,mmap.PROT_READ|mmap.PROT_WRITE)==0
        del self.anchor
        self.mapping.close()

def verify(variant,draft=None,tag="partial"):
    dest=H/f"cedrus{variant}-partial-draft" if draft is None else H/draft
    headers=R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation"/f"CEDRUSC-{variant}"
    run(dest,tag+"-model-link-with-utils",["clang","-O2","-std=gnu11","-dynamiclib",
        "-DCEDRUSC_TEST_HOOKS","-I"+str(headers),"-I"+str(dest),
        dest/"cedrusc_batch.c",H/"cedrus_partial_support.c",
        headers/"address.c",headers/"utils.c",headers/"auxfunc.c",
        R/"vendor/ngcc-opt-aarch64/sign-03/asm/sm3.S",
        "-o",dest/(tag+"-model.dylib")])
    lib=CT.CDLL(str(dest/(tag+"-model.dylib")))
    n=20 if variant.startswith("160") else 32
    header=headers/"params"/f"params-cedrusc-sm3-{variant}.h"
    lengths=[int(v.strip()) for v in re.search(r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}",header.read_text())[1].split(",")]
    rng=random.Random(0xCEDE0038+n)
    records=[]
    for op in ("prf","thash"):
        fn=getattr(lib,f"cedrusc_{op}_batch")
        fn.argtypes=[CT.c_void_p]*3+[CT.c_uint] if op=="prf" else [CT.c_void_p]*4+[CT.c_uint]
        fn.restype=None
        for count in range(5):
            for repeat in range(8):
                pub,secret=rng.randbytes(n),rng.randbytes(n)
                addr=rng.randbytes(32*count)
                value=rng.randbytes(n*count)
                ctx=EndPage(pub+secret)
                addresses=EndPage(addr)
                source=EndPage(value)
                output=EndPage(b"\xa5"*(n*count))
                try:
                    args=[output.pointer,ctx.pointer,addresses.pointer,count] if op=="prf" else [
                        output.pointer,source.pointer,ctx.pointer,addresses.pointer,count]
                    fn(*args)
                    expected=b"".join(digest(pub+addr[32*j:32*(j+1)]+(
                        secret if op=="prf" else value[n*j:n*(j+1)]))[:n] for j in range(count))
                    assert output.bytes()==expected
                    assert ctx.bytes()==pub+secret and addresses.bytes()==addr and source.bytes()==value
                    records.append(dict(op=op,count=count,repeat=repeat,output=expected.hex()))
                finally:
                    for buffer in (ctx,addresses,source,output): buffer.close()
        for count in range(5):
            for alias in ("in_place","cross_lane"):
                for offset in (0,1,7,15):
                    pub,secret=rng.randbytes(n),rng.randbytes(n)
                    addr=rng.randbytes(128)
                    value=rng.randbytes(5*n)
                    ctx=Buffer(2*n,pub+secret,offset)
                    addresses=Buffer(128,addr,offset)
                    source=Buffer(5*n,value,offset)
                    start=n if alias=="cross_lane" else 0
                    output=CT.c_void_p(CT.cast(source.pointer,CT.c_void_p).value+start)
                    args=[output,ctx.pointer,addresses.pointer,count] if op=="prf" else [
                        output,source.pointer,ctx.pointer,addresses.pointer,count]
                    fn(*args)
                    expected=b"".join(digest(pub+addr[32*j:32*(j+1)]+(
                        secret if op=="prf" else value[n*j:n*(j+1)]))[:n] for j in range(count))
                    assert source.bytes()==value[:start]+expected+value[start+n*count:]
                    assert ctx.bytes()==pub+secret and addresses.bytes()==addr
                    records.append(dict(op=op,count=count,alias=alias,offset=offset,output=expected.hex()))
    captures=[]
    fn=lib.cedrusc_wots_leaf_capture
    fn.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_uint32,CT.c_void_p,CT.c_void_p]
    fn.restype=None
    for case,index in enumerate((0,1,255,256,511,0x12345678,0xffffffff,7)):
        pub,secret=rng.randbytes(n),rng.randbytes(n)
        initial_leaf,initial_pk=rng.randbytes(32),rng.randbytes(32)
        signing=index if case%3 else 0xffffffff
        limits=[v-1 for v in lengths]
        steps=[(0,v,rng.randrange(v+1))[case%3] for v in limits]
        initial_sig=b"\xa5"*(n*len(lengths))
        expected=leaf(pub,secret,index,signing,steps,initial_leaf,initial_pk,initial_sig,limits)
        ctx=Buffer(2*n,pub+secret,case)
        step=Buffer(4*len(lengths),bytes((CT.c_uint32*len(lengths))(*steps)),case)
        signature=Buffer(len(initial_sig),initial_sig,case)
        result=Buffer(n,offset=case)
        endpoints=Buffer(len(initial_sig),offset=case)
        info=LeafInfo(CT.cast(signature.pointer,CT.c_void_p),signing,CT.cast(step.pointer,CT.c_void_p),
            (CT.c_uint32*8).from_buffer_copy(initial_leaf),(CT.c_uint32*8).from_buffer_copy(initial_pk))
        fn(result.pointer,ctx.pointer,index,CT.byref(info),endpoints.pointer)
        assert (result.bytes(),signature.bytes(),bytes(info.leaf_addr),bytes(info.pk_addr),endpoints.bytes())==expected
        assert ctx.bytes()==pub+secret and step.bytes()==bytes((CT.c_uint32*len(lengths))(*steps))
        captures.append(dict(index=index,root=expected[0].hex(),endpoints=expected[4].hex()))
    save(dest/(tag+"-model-verification.json"),dict(status="PASS",
        scope="Draft-only independent integer SM3/WOTS model; exact active input/address/output extents end at inaccessible page, counts 0..4; guarded unaligned aliases; full leaf endpoint capture.",
        full_api_acceptance_pending=True,guarded_batch_cases=len(records),captured_leaves=len(captures),
        source_sha256=sha(dest/"cedrusc_batch.c"),support_sha256=sha(H/"cedrus_partial_support.c"),
        library_sha256=sha(dest/(tag+"-model.dylib")),parameter_header_sha256=sha(header),
        records=records,captures=captures))
    print(tag.upper()+" DRAFT MODEL PASS",variant,len(records),len(captures),flush=True)

if __name__=="__main__":
    for variant in sys.argv[1:]: verify(variant)
