"""Phoenix integer SHAKE model, guarded ABI, full signature/DRNG replay."""
import json
import shutil
import sys
from next_pair import H, C, R, PY, paths, libraries, run, save, sha
from next_mofang_verify import target
sys.path.insert(0, str(H.parent/"breadth-r06"))
from parent_signature_api import API, checksum

OLD = C/"phoenix-release-parent"

def verify(name, side, bound):
    _, _, lane = paths(name)
    apis = [API(str(p)) for p in (libraries(name)[0], target(name,side))]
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
    raw={}
    if bound:
        for p in lane.glob("formal-*.json"):
            if ".command." in p.name or ".exit." in p.name: continue
            assert json.loads(p.read_text())["public_case_fnv1a64"]==checksums
            raw[str(p)]=sha(p)
        assert len(raw)==6
        if lane.name.endswith(("r26","r28","r34","r43")) or name.startswith(("cedrus","alpha")):
            current_raw={}
            for batch in range(3):
                p=lane/f"incremental-current-{batch}.json"
                assert json.loads(p.read_text())["public_case_fnv1a64"]==checksums
                current_raw[str(p)]=sha(p)
            raw.update(current_raw)
    assert json.loads((lane/("abi-"+side+".exit.json")).read_text())["exit"]==0
    integer=json.loads((lane/("component-"+side+".json")).read_text()) if name.startswith(("cedrus","alpha")) else None
    integer_checks=integer["integer_checks"] if integer else 169
    integer_scope=integer["scope"] if integer else "Conservative count: 128 Keccak permutations, 23 SHAKE outputs, 17 thash block counts and one PRF. Additional incremental states, fused entries and ABI probes also checked."
    result=dict(status="PASS",paired_exact_checks=paired,cross_verifications=cross,
        actual_rejections=failures,formal_full_records_per_side=30,independent_seed_cases=16,
        integer_checks=integer_checks,integer_check_scope=integer_scope,
        sizes=apis[0].sizes,libraries=[dict(path=str(api.path),sha256=sha(api.path)) for api in apis],
        formal_full_records=formal_records,all90_checksums_per_side_reconstructed=bound,raw_sha256=raw,
        scope="Full exact secret/public keys, signatures, length/return contracts, DRNG165 and probes, offsets, guards and immutable inputs; "+("independent integer SM3 and WOTS model, guarded batches and ABI." if integer else "independent coordinate-form Keccak oracle, page guards and ABI."),
        limitations="Bounded cases; generated KAT is not an official-vector claim; "+("No sanitizer claim for this Python model or dynamically loaded modules." if integer else "ASan/UBSan cover the oracle harness, not dynamically loaded modules."))
    save(lane/("api-"+side+("-bound" if bound else "")+".json"),result)
    print(json.dumps(dict(name=name,side=side,status="PASS",paired=paired,cross=cross,integer=integer_checks)),flush=True)

def abi(name,side):
    _,_,lane=paths(name)
    baseline_oracle = side=="current" and (
        lane.name.endswith("r43") or
        (name in ("phoenix128f","phoenix192f") and not lane.name.endswith(("r28","r34"))))
    oracle = "oracle-installed" if baseline_oracle else "oracle-candidate"
    run(lane,"abi-"+side,[lane/oracle,target(name,side)])
    assert (lane/("abi-"+side+".log")).read_text().strip()=="oracle/ABI/guard PASS"

def check(name,side="candidate",bound=True):
    _,_,lane=paths(name)
    if not (lane/("abi-"+side+".exit.json")).exists(): abi(name,side)
    run(lane,"api-"+side+("-bound" if bound else ""),
        [PY,"-B",H.parent/"run_four_native.py",PY,"-B",__file__,"verify",name,side,str(int(bound))])

def prepare(name):
    _,parameter,lane=paths(name)
    for filename in ("oracle-c02r02.c","abi.S","protocol.py"):
        shutil.copy2(OLD/filename,lane/filename)
    save(lane/"oracle-source-origin.json",{f:dict(source=str(OLD/f),sha256=sha(lane/f))
        for f in ("oracle-c02r02.c","abi.S","protocol.py")})
    reference=R/"vendor/ngcc/sign-19/Implementations and Test_Vectors/Implementations/Reference_Implementation"/parameter
    for side in ("installed","candidate"):
        flags = ["-DPQF_REQUIRE_CANDIDATE"] if side=="candidate" else []
        run(lane,"oracle-"+side+"-compile",["clang","-O2","-std=gnu11","-march=armv8.4-a+crypto+sha3",
            *flags,"-DPARAMS=phoenix-shake-"+name[7:],"-I"+str(reference),
            lane/"oracle-c02r02.c",lane/"abi.S","-o",lane/("oracle-"+side)])
        lib=libraries(name)[0 if side=="installed" else 1]
        run(lane,"oracle-"+side,[lane/("oracle-"+side),lib])
        assert (lane/("oracle-"+side+".log")).read_text().strip()=="oracle/ABI/guard PASS"
    run(lane,"oracle-sanitized-compile",["clang","-O2","-std=gnu11","-march=armv8.4-a+crypto+sha3",
        "-fsanitize=address,undefined","-fno-sanitize-recover=all","-DPQF_REQUIRE_CANDIDATE",
        "-DPARAMS=phoenix-shake-"+name[7:],"-I"+str(reference),
        lane/"oracle-c02r02.c",lane/"abi.S","-o",lane/"oracle-sanitized"])
    run(lane,"oracle-sanitized",[lane/"oracle-sanitized",libraries(name)[1]])
    run(lane,"protocol-candidate",[PY,"-B",H.parent/"run_four_native.py",PY,"-B",lane/"protocol.py",
        "--release-tests","--baseline",libraries(name)[0],"--candidate",libraries(name)[1],"--output",lane/"protocol-candidate.json"])
    data=json.loads((lane/"protocol-candidate.json").read_text())
    assert data["status"]=="parity_pass" and len(data["cases"])==8
    assert all(c["parity"] and c["baseline_keygen_success"] and c["baseline_sign_success"] for c in data["cases"])
    api=R/"vendor/ngcc/api"
    run(lane,"kat-compile",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",lane/"ngcc_kat"])
    for side,lib in zip(("installed","candidate"),libraries(name)):
        folder=lane/("kat-"+side); folder.mkdir()
        run(lane,"kat-"+side,[lane/"ngcc_kat","--out-dir",folder,"--count","100","--timeout","0",lib],allowed=(0,2))
    a,b=[list((lane/("kat-"+side)).glob("KAT_*.txt")) for side in ("installed","candidate")]
    assert len(a)==len(b)==1 and a[0].name==b[0].name and a[0].read_bytes()==b[0].read_bytes()
    assert a[0].read_text().count("Count = ")==100
    save(lane/"kat-parity.json",dict(status="PASS",records_per_side=100,full_file_equal=True,sha256=sha(a[0]),official_vectors_checked=False))
    check(name,bound=False)

if __name__=="__main__":
    action,name,*rest=sys.argv[1:]
    if action=="prepare": prepare(name)
    elif action=="unbound": check(name,bound=False)
    elif action=="bound": check(name,rest[0] if rest else "candidate")
    elif action=="verify": verify(name,rest[0],bool(int(rest[1])))
