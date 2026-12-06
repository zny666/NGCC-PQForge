"""Independent Vedak768 patch, preserved512, proof, KAT and raw timing review."""
import hashlib
import json
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r04"))
from review_hash_samples import review
from review_samples import sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/vedak1024-breadth-r09")

def load(path):
    return json.loads(path.read_bytes())

def bind(value):
    if isinstance(value, dict):
        if "path" in value and value.get("sha256"):
            path = Path(value["path"])
            if not path.is_absolute():
                path = LANE / path
            assert sha(path) == value["sha256"], str(path)
        for child in value.values():
            bind(child)
    elif isinstance(value, list):
        for child in value:
            bind(child)

def patch_outputs(path):
    outputs = {}
    for block in path.read_bytes().split(b"diff --git ")[1:]:
        lines = block.split(b"\n")
        if lines[-1] == b"":
            lines.pop()
        plus = next(i for i, line in enumerate(lines) if line.startswith(b"+++ b/"))
        rel = lines[plus].removeprefix(b"+++ b/").decode()
        assert rel.startswith("vendor/ngcc-opt-aarch64/hash-27/")
        new = lines[plus-1] == b"--- /dev/null"
        original = [] if new else (REPO / rel).read_bytes().splitlines(keepends=True)
        cursor, output, i = 0, [], plus+1
        while i < len(lines):
            match = re.fullmatch(rb"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*", lines[i])
            assert match, (rel, lines[i])
            start = int(match[1])-1 if int(match[1]) else 0
            assert start >= cursor
            output.extend(original[cursor:start])
            cursor = start
            consumed, added = 0, 0
            i += 1
            while i < len(lines) and not lines[i].startswith(b"@@"):
                line = lines[i]
                assert line[:1] in (b"+", b"-", b" "), (rel, line)
                content = line[1:] + b"\n"
                if line[:1] in (b"-", b" "):
                    assert original[cursor] == content, (rel, cursor)
                    cursor += 1
                    consumed += 1
                if line[:1] in (b"+", b" "):
                    output.append(content)
                    added += 1
                i += 1
            assert consumed == int(match[2] or b"1") and added == int(match[4] or b"1")
        output.extend(original[cursor:])
        outputs[rel] = b"".join(output)
    assert len(outputs) == 3
    return outputs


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
            assert outputs[rel]==actual or outputs[rel]==actual.replace(b"\r\n",b"\n")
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
    (HERE/"vedak1024-parent-review.json").write_text(json.dumps(review_result,indent=2)+"\n")
    print("PASS independent source/table/raw review; ordinary rebuild and full API pending")

if __name__=="__main__": main()
