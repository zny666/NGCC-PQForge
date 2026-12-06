"""Read-only final binding verification; no retiming or repository edits."""
import difflib
import hashlib
import json
from pathlib import Path
import re
import sys

L = Path(__file__).resolve().parent
sys.path.insert(0, str(L/"parent-tools"))
from review_hash_samples import review


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()


def load(path):
    return json.loads(path.read_text())


def bindings(value):
    if isinstance(value,dict):
        if {"path","sha256"} <= value.keys():
            path = Path(value["path"])
            assert sha(path if path.is_absolute() else L/path) == value["sha256"], path
        for child in value.values():
            bindings(child)
    elif isinstance(value,list):
        for child in value:
            bindings(child)


final, proof, source, result = [load(L/name) for name in (
    "FINAL-BINDING.json","proof-manifest.json","source-manifest.json","result.json")]
assert final["baseline_head"] == result["baseline_head"] == load(L/"assignment.json")["baseline_head"]
assert final["status"] == result["status"] == "PROMOTE"
bindings(final)
bindings(source)
bindings(proof)
for name,digest in final["artifacts"].items():
    assert sha(L/name) == digest,name
for name,digest in proof["artifact_hashes"].items():
    assert sha(L/name) == digest,name
paths = {side:[str(L/f"formal-{side}-{batch}.json") for batch in range(3)]
         for side in ("installed","candidate")}
reviewed = review("hash-27","Vedak-1024",paths,256)
assert reviewed == load(L/"timing-review.json")
assert reviewed["statistics"] == result["statistics"]
assert reviewed["parent_timing_gate"] == "PASS"
for entry in result["raw"]:
    command = load(L/entry["command"])
    assert command["argv"] == [str(L/"timing-runner"),"speed-cpu",
        str(L/result["libraries"][entry["side"]]["lane_path"]),"30",str(L/entry["path"]),"56","256"]
    assert load(L/entry["exit"])["exit"] == 0
for entry in proof["command_records"]:
    assert load(L/(entry["name"]+".exit.json"))["exit"] == entry["exit"]
base = "vendor/ngcc-opt-aarch64/hash-27"
old,new = L/"installed/project",L/"candidate/project"
oldcfg,newcfg = load(old/base/"implementation.json"),load(new/base/"implementation.json")
assert newcfg["parameters"] == oldcfg["parameters"]+["Vedak-1024"]
assert newcfg["assembly"] == oldcfg["assembly"]
assert newcfg["overrides"]["Vedak-512"] == oldcfg["overrides"]["Vedak-512"]
assert newcfg["overrides"]["Vedak-768"] == oldcfg["overrides"]["Vedak-768"]
chunks = []
for rel in ("asm/sbox1024.S","glue/Vedak-1024/CryptHash_AlgorithmInstance.c","implementation.json"):
    target = base+"/"+rel
    before = (old/target).read_text().splitlines(keepends=True) if (old/target).exists() else []
    after = (new/target).read_text().splitlines(keepends=True)
    chunks.extend(["diff --git a/"+target+" b/"+target+"\n",
        *([] if before else ["new file mode 100644\n"]),
        *difflib.unified_diff(before,after,fromfile="a/"+target if before else "/dev/null",tofile="b/"+target)])
assert (L/"promotion.patch").read_text() == "".join(chunks)
original = (old/"vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-1024/CryptHash_AlgorithmInstance.c").read_text()
start,stop = original.index("static void apply_S("),original.index("static void apply_L(")
replacement = "/* Bytewise nibble substitution over exactly 40 words. */\nextern void pqf_vedak1024_sbox(u64 state[VEDAK_STATE_WORDS]);\n\nstatic void apply_S(u64 state[VEDAK_STATE_WORDS])\n{\n    pqf_vedak1024_sbox(state);\n}\n\n"
assert (new/base/"glue/Vedak-1024/CryptHash_AlgorithmInstance.c").read_text() == original[:start]+replacement+original[stop:]
asm = (new/base/"asm/sbox1024.S").read_text()
assert asm == (old/base/"asm/sbox.S").read_text().replace("pqf_vedak512_sbox","pqf_vedak1024_sbox")
assert "mov w2, #20" in asm and "str q2, [x0], #16" in asm
assert set(re.findall(r"\bx(\d+)\b",asm)) <= {"0","1","2"}
assert not re.search(r"\b(sp|bl|blr)\b",asm)
for path in (old/base).rglob("*"):
    if path.is_file() and path.name != "implementation.json":
        assert sha(path) == sha(new/path.relative_to(old))
mapping = (L/"candidate/expanded-mapping.mk").read_text()
assert "sbox1024.S" in mapping and "PQF_REMOVE_Vedak-1024 := src/Vedak-1024/CryptHash_AlgorithmInstance.c" in mapping
assert "_pqf_vedak1024_sbox" in (L/"disassembly-candidate.stdout").read_text()
count = 0
for record in proof["kat"]["files"]:
    a,b = [L/("kat-"+side)/record["file"] for side in ("installed","candidate")]
    assert a.read_bytes() == b.read_bytes()
    assert sha(a) == record["sha256"]
    assert len(re.findall(r"(?m)^Dst = [0-9A-F]{256}$",a.read_text())) == record["records"]
    count += record["records"]
assert count == 4100
assert load(L/"direct-api.json")["paired_exact_checks"] == 1988
assert load(L/"edges.json")["paired_exact_checks"] == 576
for name in ("oracle","oracle-san"):
    assert load(L/(name+".exit.json"))["exit"] == 0
    assert "87 independent complete integer digest cases" in (L/(name+".stdout")).read_text()
assert sha(L/source["installation"]["cmake_installed"]["path"]) == result["libraries"]["installed"]["sha256"]
print(json.dumps({"status":"PASS","bound_artifacts":len(proof["artifact_hashes"]),
    "commands":len(proof["command_records"]),"kat_records_per_side":count,
    "final_binding_sha256":sha(L/"FINAL-BINDING.json"),"one_formal_sequence":True,
    "wall":reviewed["statistics"]["wall"]["e2e_reduction_percent"]}))
