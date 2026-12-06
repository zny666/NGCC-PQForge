"""Guard Alpha's PRF/thash batching and verify full leaves with an integer model."""
import ctypes as CT
import random
import sys
from next_pair import H,R,paths,libraries,save,sha
from next_mofang_verify import target
from next_cedrus_components import LeafInfo
from next_cedrus_model import compress,digest
from next_alpha_model import leaf
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import Buffer

def components(name,side):
    assert name=="alpha160f"
    _,_,lane=paths(name)
    lib=CT.CDLL(str(target(name,side)))
    reference=CT.CDLL(str(libraries(name)[0]))
    rng=random.Random(0xA160F)
    trampoline=CT.CDLL(str(lane/"abi.dylib")).pqf_check_abi
    trampoline.argtypes,trampoline.restype=[CT.c_void_p]*9,CT.c_int
    kernel=lib.pqf_sm3_compress4
    kernel.argtypes,kernel.restype=[CT.c_void_p]*2,None
    integer_checks=0
    batch_records=[]
    wots_records=[]
    assert digest(b"abc").hex()=="66c7f0f462eeedd9d1f2d46bdc10e4e24167c4875cf2f7a2297da02b8f4ba8e0"
    assert digest(b"abcd"*16).hex()=="debe9ff92275b8a138604889c18e5a4d6fdb70e5387e5765293dcba39c0c5732"
    for case in range(128):
        states=[[rng.getrandbits(32) for _ in range(8)] for _ in range(4)]
        blocks=[rng.randbytes(64) for _ in range(4)]
        if case<4: states=[[0xffffffff if i==case else 0]*8 for i in range(4)]
        packed=(CT.c_uint32*32)(*[states[i][w] for w in range(8) for i in range(4)])
        words=(CT.c_uint32*64)(*[int.from_bytes(blocks[i][4*w:4*w+4],"big") for w in range(16) for i in range(4)])
        state=Buffer(128,bytes(packed),case%16)
        source=Buffer(256,bytes(words),case%16)
        assert trampoline(CT.cast(kernel,CT.c_void_p),state.pointer,source.pointer,*([None]*6))==0
        expected=[compress(s,b) for s,b in zip(states,blocks)]
        assert list((CT.c_uint32*32).from_buffer_copy(state.bytes()))==[expected[i][w] for w in range(8) for i in range(4)]
        assert source.bytes()==bytes(words)
        integer_checks+=4
    if side!="current":
        for operation in ("prf","thash"):
            fn=getattr(lib,"alpha160_"+operation+"_batch")
            fn.argtypes=[CT.c_void_p]*3+[CT.c_uint] if operation=="prf" else [CT.c_void_p]*4+[CT.c_uint]
            fn.restype=None
            for count in range(5):
                for alias in ("distinct","in_place","cross_lane"):
                    for offset in (0,1,7,15):
                        pub,secret=rng.randbytes(20),rng.randbytes(20)
                        addresses,inputs=rng.randbytes(128),rng.randbytes(80)
                        seed=Buffer(20,secret if operation=="prf" else pub,offset)
                        addr=Buffer(128,addresses,offset)
                        data=Buffer(100,inputs+b"\xa5"*20,offset)
                        out=data if alias!="distinct" else Buffer(80,offset=offset)
                        pointer=CT.cast(CT.byref(data.storage,data.offset+20),CT.c_void_p) if alias=="cross_lane" else out.pointer
                        before=out.bytes()
                        args=[pointer,seed.pointer,addr.pointer,count] if operation=="prf" else [pointer,data.pointer,seed.pointer,addr.pointer,count]
                        assert trampoline(CT.cast(fn,CT.c_void_p),*args,*([None]*(8-len(args))))==0
                        expected=b"".join(digest((secret+addresses[i*32:(i+1)*32]) if operation=="prf" else (pub+addresses[i*32:(i+1)*32]+inputs[i*20:(i+1)*20]))[:20] for i in range(count))
                        start=20 if alias=="cross_lane" else 0
                        assert out.bytes()==before[:start]+expected+before[start+count*20:]
                        assert seed.bytes()==(secret if operation=="prf" else pub) and addr.bytes()==addresses
                        if alias=="distinct": assert data.bytes()==inputs+b"\xa5"*20
                        batch_records.append(dict(operation=operation,count=count,alias=alias,offset=offset,output=expected.hex()))
                        integer_checks+=count
    limits=[16]*5+[17]*35
    for case in range(12):
        pub,secret=rng.randbytes(20),rng.randbytes(20)
        index=[0,1,2,3,255,256,511,0x12345678,0xffffffff,4,7,254][case]
        signing=index if case%3 else 0xffffffff
        steps=[(0,top,rng.randrange(top+1))[case%3] for top in limits]
        initial_leaf,initial_pk=rng.randbytes(32),rng.randbytes(32)
        initial_sig=b"\xa5"*800
        expected=leaf(pub,secret,index,signing,steps,initial_leaf,initial_pk,initial_sig)
        observed=[]
        for module in (reference,lib):
            pub_buffer,sk_buffer=Buffer(20,pub,case%16),Buffer(20,secret,case%16)
            step=Buffer(160,bytes((CT.c_uint32*40)(*steps)),case%16)
            signature=Buffer(800,initial_sig,case%16)
            dest=Buffer(20,offset=case%16)
            info=LeafInfo(CT.cast(signature.pointer,CT.c_void_p),signing,CT.cast(step.pointer,CT.c_void_p),
                (CT.c_uint32*8).from_buffer_copy(initial_leaf),(CT.c_uint32*8).from_buffer_copy(initial_pk))
            fn=module.wots_gen_leafx1
            fn.argtypes,fn.restype=[CT.c_void_p,CT.c_void_p,CT.c_void_p,CT.c_uint32,CT.c_void_p],None
            assert trampoline(CT.cast(fn,CT.c_void_p),dest.pointer,sk_buffer.pointer,pub_buffer.pointer,
                CT.c_void_p(index),CT.byref(info),*([None]*3))==0
            value=(dest.bytes(),signature.bytes(),bytes(info.leaf_addr),bytes(info.pk_addr))
            assert value==expected[:4],case
            assert pub_buffer.bytes()==pub and sk_buffer.bytes()==secret
            assert step.bytes()==bytes((CT.c_uint32*40)(*steps))
            observed.append(value)
        assert observed[0]==observed[1]
        integer_checks+=40
        wots_records.append(dict(index=index,signing=signing,steps=steps,pub_seed=pub.hex(),sk_seed=secret.hex(),
            leaf_address=initial_leaf.hex(),pk_address=initial_pk.hex(),
            endpoints=expected[4].hex(),root=expected[0].hex(),signature=expected[1].hex(),
            final_leaf_address=expected[2].hex(),final_pk_address=expected[3].hex()))
    save(lane/("component-"+side+".json"),dict(status="PASS",integer_checks=integer_checks,
        compression_cases=128,batch_records=batch_records,wots_records=wots_records,
        effective_chain_lengths=[v+1 for v in limits],
        library=dict(path=str(target(name,side)),sha256=sha(target(name,side))),
        scope="Independent integer SM3: standard known answers, 128 four-lane compressors; 12 full reversed-order Alpha leaves, 52-byte secret/address PRF and 72-byte thash, root/signature/address parity, counts 0..4, guards, unaligned/in-place/cross-lane outputs, five-argument leaf ABI."))
    print("ALPHA COMPONENT PASS",side,integer_checks,flush=True)

if __name__=="__main__": components(*sys.argv[1:])
