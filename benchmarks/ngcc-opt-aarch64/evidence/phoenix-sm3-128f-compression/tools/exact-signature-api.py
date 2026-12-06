def exact_api(t,p,side):
    lane=t.lane/p
    apis=[API(str(t.module(p,label))) for label in ("reference",side)]
    assert apis[0].sizes==apis[1].sizes
    formal_records, checksums = [], []
    paired = cross = failures = 0
    for case in range(46):
        formal = case<30
        seed = bytes((j+(case>>((j%8)*8)))&255 for j in range(48)) if formal else bytes((j*7+case*19)&255 for j in range(48))
        length = 56 if formal else (0,1,7,15,16,31,32,55,56,63,64,127,128,255,256,1024)[case-30]
        message = bytes(range(56)) if formal else bytes((i*13+case)&255 for i in range(length))
        keys, signatures = [], []
        for api in apis:
            api.seed(seed)
            keys.append(api.keygen(case%16))
        assert keys[0]==keys[1]
        paired+=1
        for api,key in zip(apis,keys):
            signatures.append(api.sign(key[1],message,(case+3)%16))
        assert signatures[0]==signatures[1] and signatures[0][0]==0
        assert 0<signatures[0][1]<=apis[0].sizes["sig"]
        valid_signatures = [sn[2][:sn[1]] for sn in signatures]
        paired+=1
        verified = [api.verify(key[0],sn,message,case%16) for api,key,sn in zip(apis,keys,valid_signatures)]
        assert verified[0]==verified[1] and verified[0][0]==0
        paired+=1
        for side_index,api in enumerate(apis):
            assert api.verify(keys[1-side_index][0],valid_signatures[1-side_index],message,7)==verified[side_index]
            cross+=1
        if formal:
            changed = bytes([message[0]^128])+message[1:]
            rejected = [api.verify(key[0],sn,changed,1) for api,key,sn in zip(apis,keys,valid_signatures)]
            assert rejected[0]==rejected[1] and rejected[0][0]!=0
            failures+=1
            checksums.append(checksum((keys[0][0],changed,valid_signatures[0],b"")))
            formal_records.append(dict(
                pk=keys[0][0].hex(),sk=keys[0][1].hex(),message=message.hex(),
                signature=valid_signatures[0].hex(),signature_length=signatures[0][1],
                full_signature_buffer=signatures[0][2].hex(),keygen_drng=keys[0][2].hex(),
                sign_drng=signatures[0][3].hex(),verify_drng=verified[0][1].hex(),
                post_verify_probe=verified[0][2][0].hex(),public_case_fnv1a64=checksums[-1]))
        else:
            for pos in (0,len(valid_signatures[0])//2,len(valid_signatures[0])-1):
                changed = bytearray(valid_signatures[0]); changed[pos]^=128
                observed = [api.verify(key[0],bytes(changed),message,15) for api,key in zip(apis,keys)]
                assert observed[0]==observed[1] and observed[0][0]!=0
                failures+=1
            for pk_claim,sig_claim in ((0,len(valid_signatures[0])),(apis[0].sizes["pk"]-1,len(valid_signatures[0])),
                                       (apis[0].sizes["pk"],0),(apis[0].sizes["pk"],len(valid_signatures[0])-1)):
                observed = [api.verify(key[0],valid_signatures[0],message,3,pk_claim,sig_claim) for api,key in zip(apis,keys)]
                assert observed[0]==observed[1]
                paired+=1
    result=dict(status="PASS",paired_exact_checks=paired,cross_verifications=cross,
        actual_rejections=failures,formal_full_records_per_side=30,independent_seed_cases=16,
        sizes=apis[0].sizes,formal_full_records=formal_records,runner_fingerprints=checksums,
        libraries=[dict(path=str(a.path),sha256=sha(a.path)) for a in apis],
        scope="Exact full keys and signature buffers, return/length contracts, RNG165 and probes, guards, offsets, message/signature/length rejection and cross verification.",
        limitations="Bounded cases; generated KAT is not an official-vector claim.")
    save(lane/("api-"+side+".json"),result)
    print("PHOENIX SM3 FULL API PASS",side,paired,cross,failures,flush=True)
    return checksums
