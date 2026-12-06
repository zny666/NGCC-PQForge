"""Guarded raw-byte batch hashes and full WOTS leaf integer equivalence."""
import ctypes as CT
import json
import random
import sys
from next_pair import H, R, paths, libraries, save, sha
from next_mofang_verify import target
from next_cedrus_model import digest, compress, leaf
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import Buffer

class LeafInfo(CT.Structure):
    _fields_=[("wots_sig",CT.c_void_p),("wots_sign_leaf",CT.c_uint32),
              ("wots_steps",CT.c_void_p),("leaf_addr",CT.c_uint32*8),
              ("pk_addr",CT.c_uint32*8)]

def components(name,side):
    _,_,lane=paths(name)
    assert name in ("cedrus160f","cedrus256f","cedrus160s","cedrus256s","cedrus384f","cedrus384s","cedrus512f","cedrus512s")
    n,chains={"cedrus160f":(20,40),"cedrus256f":(32,64),
              "cedrus160s":(20,26),"cedrus256s":(32,42),"cedrus384f":(48,76),"cedrus384s":(48,94),
              "cedrus512f":(64,102),"cedrus512s":(64,101)}[name]
    hash_output=digest
    leaf_output=leaf
    if name=="cedrus384f":
        from next_cedrus384_model import xof,leaf as leaf384
        hash_output=xof
        leaf_output=lambda pub,secret,index,signing,steps,addr,pk,sig,limits: leaf384(pub,secret,index,signing,steps,addr,pk,sig)
    if name=="cedrus384s":
        from next_n48_s_model import xof,leaf as leaf384s
        hash_output=xof
        leaf_output=lambda pub,secret,index,signing,steps,addr,pk,sig,limits: leaf384s(pub,secret,index,signing,steps,addr,pk,sig,limits)
    if name in ("cedrus512f","cedrus512s"):
        from next_cedrus384_model import xof
        from next_cedrus_n64_model import leaf as leaf512
        hash_output=lambda message: xof(message,64)
        leaf_output=lambda pub,secret,index,signing,steps,addr,pk,sig,limits: leaf512(pub,secret,index,signing,steps,addr,pk,sig,limits,bottom)
    limits=([31,31]+[63]*24 if name=="cedrus160s" else
            [31]+[63]*41 if name=="cedrus256s" else [31]*76 if name=="cedrus384f" else [15]*94 if name=="cedrus384s" else [15]+[31]*101 if name=="cedrus512f" else [31]*101 if name=="cedrus512s" else [7,7]+[15]*(chains-2))
    header=H if name.endswith("f") and name!="cedrus512f" else (
        R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation"/
        ("CEDRUSC-"+name[6:])/"params"/("params-cedrusc-sm3-"+name[6:]+".h"))
    if name.endswith("s") or name=="cedrus512f":
        import re
        lengths=[int(v.strip()) for v in re.search(r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}",header.read_text())[1].split(",")]
        assert [v-1 for v in lengths]==limits
        if name in ("cedrus512f","cedrus512s"):
            height=int(re.search(r"#define SPX_FULL_HEIGHT (\d+)",header.read_text())[1])
            layers=int(re.search(r"#define SPX_D (\d+)",header.read_text())[1])
            bottom=(height+layers-1)//layers
    lib=CT.CDLL(str(target(name,side)))
    reference=CT.CDLL(str(libraries(name)[0]))
    rng=random.Random(0xCED256)
    records=[]
    integer_checks=0
    kernel=lib.pqf_sm3_compress4
    kernel.argtypes,kernel.restype=[CT.c_void_p,CT.c_void_p],None
    trampoline=CT.CDLL(str(lane/"abi.dylib")).pqf_check_abi
    trampoline.argtypes,trampoline.restype=[CT.c_void_p]*9,CT.c_int
    for case in range(128):
        states=[[rng.getrandbits(32) for _ in range(8)] for _ in range(4)]
        blocks=[rng.randbytes(64) for _ in range(4)]
        if case<4:
            states=[[0xffffffff if lane_index==case else 0]*8 for lane_index in range(4)]
        packed=(CT.c_uint32*32)(*[states[l][w] for w in range(8) for l in range(4)])
        words=(CT.c_uint32*64)(*[int.from_bytes(blocks[l][4*w:4*w+4],"big") for w in range(16) for l in range(4)])
        state=Buffer(128,bytes(packed),case%16)
        source=Buffer(256,bytes(words),case%16)
        assert trampoline(CT.cast(kernel,CT.c_void_p),state.pointer,source.pointer,*([None]*6))==0
        observed=list((CT.c_uint32*32).from_buffer_copy(state.bytes()))
        expected=[compress(s,b) for s,b in zip(states,blocks)]
        assert observed==[expected[l][w] for w in range(8) for l in range(4)]
        assert source.bytes()==bytes(words)
        integer_checks+=4
    batch_records=[]
    has_batch=hasattr(lib,"cedrusc_prf_batch")
    assert side=="current" or has_batch
    if has_batch:
        for operation in ("prf","thash"):
            fn=getattr(lib,"cedrusc_"+operation+"_batch")
            fn.argtypes=[CT.c_void_p]*3+[CT.c_uint] if operation=="prf" else [CT.c_void_p]*4+[CT.c_uint]
            fn.restype=None
            for count in range(5):
                for alias in ("distinct","in_place","cross_lane"):
                    for offset in (0,1,7,15):
                        pub,secret=rng.randbytes(n),rng.randbytes(n)
                        addresses=rng.randbytes(128)
                        inputs=rng.randbytes(4*n)
                        ctx=Buffer(2*n,pub+secret,offset)
                        addr=Buffer(128,addresses,offset)
                        data=Buffer(5*n,inputs+b"\xa5"*n,offset)
                        out=data if alias!="distinct" else Buffer(4*n,offset=offset)
                        output_pointer=CT.cast(CT.byref(data.storage,data.offset+n),CT.c_void_p) if alias=="cross_lane" else out.pointer
                        before=out.bytes()
                        args=[output_pointer,ctx.pointer,addr.pointer,count] if operation=="prf" else [output_pointer,data.pointer,ctx.pointer,addr.pointer,count]
                        assert trampoline(CT.cast(fn,CT.c_void_p),*args,*([None]*(8-len(args))))==0
                        expected=b"".join(hash_output(pub+addresses[l*32:(l+1)*32]+(secret if operation=="prf" else inputs[l*n:(l+1)*n]))[:n] for l in range(count))
                        got=out.bytes()
                        start=n if alias=="cross_lane" else 0
                        assert got==before[:start]+expected+before[start+count*n:]
                        assert ctx.bytes()==pub+secret and addr.bytes()==addresses
                        if alias=="distinct": assert data.bytes()==inputs+b"\xa5"*n
                        integer_checks+=count
                        batch_records.append(dict(operation=operation,count=count,alias=alias,offset=offset,output=expected.hex()))
    for case in range(12):
        pub,secret=rng.randbytes(n),rng.randbytes(n)
        index=([0,1,2,3,255,256,511,0x12345678,0xffffffff,4,7,254][case]
               if name.endswith("s") else case%5)
        signing=index if case%3!=0 else 0xffffffff
        steps=[(0,top,rng.randrange(top+1))[case%3] for top in limits]
        initial_leaf,initial_pk=rng.randbytes(32),rng.randbytes(32)
        initial_sig=b"\xa5"*(chains*n)
        expected=leaf_output(pub,secret,index,signing,steps,initial_leaf,initial_pk,initial_sig,limits)
        observed=[]
        for module in (reference,lib):
            ctx=Buffer(2*n,pub+secret,case%16)
            step=Buffer(4*chains,bytes((CT.c_uint32*chains)(*steps)),case%16)
            signature=Buffer(chains*n,initial_sig,case%16)
            dest=Buffer(n,offset=case%16)
            info=LeafInfo(CT.cast(signature.pointer,CT.c_void_p),signing,CT.cast(step.pointer,CT.c_void_p),
                (CT.c_uint32*8).from_buffer_copy(initial_leaf),(CT.c_uint32*8).from_buffer_copy(initial_pk))
            fn=module.wots_gen_leafx1
            fn.argtypes,fn.restype=[CT.c_void_p,CT.c_void_p,CT.c_uint32,CT.c_void_p],None
            fn(dest.pointer,ctx.pointer,index,CT.byref(info))
            value=(dest.bytes(),signature.bytes(),bytes(info.leaf_addr),bytes(info.pk_addr))
            assert value==expected[:4],case
            assert ctx.bytes()==pub+secret and step.bytes()==bytes((CT.c_uint32*chains)(*steps))
            observed.append(value)
        assert observed[0]==observed[1]
        integer_checks+=chains
        records.append(dict(index=index,signing=signing,steps=steps,pub_seed=pub.hex(),sk_seed=secret.hex(),
            leaf_address=initial_leaf.hex(),pk_address=initial_pk.hex(),
            endpoints=expected[4].hex(),root=expected[0].hex(),signature=expected[1].hex(),
            final_leaf_address=expected[2].hex(),final_pk_address=expected[3].hex()))
    save(lane/("component-"+side+".json"),dict(status="PASS",integer_checks=integer_checks,
        chain_lengths=[v+1 for v in limits],parameter_header_sha256=sha(header) if name.endswith("s") or n==64 else None,
        batch_records=batch_records,wots_records=records,compression_cases=128,
        library=dict(path=str(target(name,side)),sha256=sha(target(name,side))),
        scope=f"Independent integer SM3 feedforward: 128 four-lane compressions; 12 full {chains}-chain WOTS leaves, N={n}, with endpoint/root/capture/address parity; "+(f"counter 1/2 XOF with {n}-byte output; " if n>32 else "")+("bounded batch counts 0..4, unaligned guards, in-place and cross-lane aliases, AAPCS64 preserved registers." if has_batch else "Frozen baseline has no new batch entry points; its compression and full WOTS interfaces are checked."),
        batch_entrypoints_verified=has_batch))
    print("COMPONENT PASS",name,side,integer_checks,flush=True)

if __name__=="__main__": components(*sys.argv[1:])
