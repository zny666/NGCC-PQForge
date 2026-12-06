def verify(t,p,side):
    with budget.slot():
        if (t.lane/p/("api-"+side+".json")).exists():
            api_record=json.loads((t.lane/p/("api-"+side+".json")).read_text())
            component=json.loads((t.lane/p/("oracle-"+side+".json")).read_text())
            assert api_record["status"]==component["status"]=="PASS"
            assert api_record["libraries"][1]["sha256"]==sha(t.module(p,side))
            assert component["libraries"][1]["sha256"]==sha(t.module(p,side))
            fp=api_record["runner_fingerprints"]
        else:
            component=checks(t.module(p,"reference"),t.module(p,side),t.lane/"abi.dylib")
            save(t.lane/p/("oracle-"+side+".json"),component)
            scope=dict(API=API,checksum=checksum,save=save,sha=sha)
            exec(compile((t.lane/"exact-signature-api.py").read_text(),"exact-signature-api.py","exec"),scope)
            fp=scope["exact_api"](t,p,side)
        # ABI at actual keygen/sign/verify APIs, with deterministic first-case output.
        api=API(str(t.module(p,side)));U=CT.c_ulonglong;B=CT.c_ubyte
        pk,sk,sn=[(B*api.sizes[k])() for k in ("pk","sk","sig")]
        CT.memset(sn,0xA5,api.sizes["sig"])
        message=(B*56)(*range(56));pl,sl,nl=U(),U(),U()
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        def call(name,*args):
            values=[CT.c_void_p(a) if isinstance(a,int) else CT.cast(a,CT.c_void_p) for a in args]
            assert abi(CT.cast(getattr(api.lib,name),CT.c_void_p),*values,*([None]*(8-len(values))))==0
        api.seed(bytes(range(48)));call("sig_keygen",pk,CT.byref(pl),sk,CT.byref(sl))
        assert (pl.value,sl.value)==(api.sizes["pk"],api.sizes["sk"])
        call("sig_sign",sk,sl.value,message,56,sn,CT.byref(nl))
        assert 0<nl.value<=api.sizes["sig"]
        assert api.verify(bytes(pk),bytes(sn)[:nl.value],bytes(message),0)[0]==0
        call("sig_verify",pk,pl.value,sn,nl.value,message,56)
        record=json.loads((t.lane/p/("api-"+side+".json")).read_text())["formal_full_records"][0]
        assert bytes(pk).hex()==record["pk"] and bytes(sk).hex()==record["sk"]
        assert bytes(sn).hex()==record["full_signature_buffer"] and nl.value==record["signature_length"]
        save(t.lane/p/("runner-abi-"+side+".json"),dict(status="PASS",api_abi=True,kernel_abi=True,fingerprints=fp))
    return fp
