"""Prepare an independent review and integer/full-output parent for Vedak1024."""
from pathlib import Path
H = Path(__file__).resolve().parent
old = H.parent / "breadth-r07"
text = (old / "review_vedak.py").read_text()
text = text[:text.index("def main():")]
text = text.replace("vedak768-breadth-r07","vedak1024-breadth-r09")
text += '''
def main():
    import runpy
    runpy.run_path(str(LANE/"verify.py"),run_name="__main__")
    result=load(LANE/"result.json")
    outputs=patch_outputs(LANE/"promotion.patch")
    receipt=load(LANE/"candidate/build/hash-27.build.json")
    assert receipt["build_exit"]==0 and receipt["parameters"]==["Vedak-1024"]
    for rel,digest in receipt["inputs_sha256"].items():
        assert sha(LANE/"candidate/project"/rel)==sha(Path(receipt["source_snapshot"])/rel)==digest
        if rel in outputs:
            actual=(Path(receipt["source_snapshot"])/rel).read_bytes()
            assert outputs[rel]==actual or outputs[rel]==actual.replace(b"\\r\\n",b"\\n")
        else: assert sha(REPO/rel)==digest
    cfg="vendor/ngcc-opt-aarch64/hash-27/implementation.json"
    before,after=load(REPO/cfg),load(LANE/"candidate/project"/cfg)
    assert after["parameters"]==before["parameters"]+["Vedak-1024"]
    retained=dict(after)
    retained["parameters"]=before["parameters"]
    retained["overrides"]={p:after["overrides"][p] for p in before["parameters"]}
    assert retained==before
    asm=(LANE/"candidate/project/vendor/ngcc-opt-aarch64/hash-27/asm/sbox1024.S").read_text()
    ref=(REPO/"vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-1024/CryptHash_AlgorithmInstance.c").read_text()
    table=[int(x,16) for x in re.findall(r"0x([0-9A-Fa-f]+)",ref.split("static const u8 S_BOX_8[256] = {",1)[1].split("};",1)[0])]
    nibble=list(map(int,asm.split(".byte ",1)[1].splitlines()[0].split(",")))
    assert len(table)==256 and len(nibble)==16
    assert all(table[x]==nibble[x&15]|(nibble[x>>4]<<4) for x in range(256))
    paths={side:[str(LANE/f"formal-{side}-{b}.json") for b in range(3)] for side in ("installed","candidate")}
    review_result=review("hash-27","Vedak-1024",paths,256)
    assert review_result["statistics"]==result["statistics"] and review_result["parent_timing_gate"]=="PASS"
    libraries={}
    for side,info in result["libraries"].items():
        path=LANE/info["lane_path"]
        assert sha(path)==info["sha256"]
        libraries[side]={"path":str(path),"sha256":sha(path)}
    review_result.update(decision="PROMOTE",parent_source_gate="PASS",parent_evidence_gate="PASS",
        parent_correctness_gate="PENDING_NATIVE_PARENT",libraries=libraries,
        accepted_build_path=str(LANE/"candidate/build/hash-27.build.json"),
        accepted_overlay_sha256=receipt["inputs_sha256"],
        patch_outputs_sha256={rel:sha(Path(receipt["source_snapshot"])/rel) for rel in outputs},
        raw_sha256={p:sha(Path(p)) for paths_side in paths.values() for p in paths_side},
        result_sha256=sha(LANE/"result.json"),limitations=result["limitations"])
    (HERE/"vedak1024-parent-review.json").write_text(json.dumps(review_result,indent=2)+"\\n")
    print("PASS independent source/table/raw review; ordinary rebuild and full API pending")

if __name__=="__main__": main()
'''
(H/"review_vedak1024.py").write_text(text)
text=(old/"parent_vedak.py").read_text()
text=text.replace("vedak768","vedak1024").replace("Vedak-768","Vedak-1024")
text=text.replace("expected = digest(message, 448, 768)","expected = digest(message, 448, 1024)")
text=text.replace("Guard(96,offset=","Guard(128,offset=").replace("api.lib.CryptHash(768,","api.lib.CryptHash(1024,")
(H/"parent_vedak1024.py").write_text(text)
print("Prepared isolated Vedak1024 parent checks.")
