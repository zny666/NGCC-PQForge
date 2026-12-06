"""Frozen FEILIAN trial: eliminate allocation for at most one message block."""
import re
import shutil
import sys
from next_pair import R,paths,sha,save
name=sys.argv[1]
identity,parameter,lane=paths(name)
assert name.startswith("feilian")
lane.mkdir()
for side in ("installed","candidate"):
    root=lane/side/"project"; root.mkdir(parents=True)
    for folder in ("tools","src","include","cmake","tests","metadata"):
        shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
    shutil.copy2(R/"CMakeLists.txt",root/"CMakeLists.txt")
    (root/"vendor").mkdir()
    (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
    base=root/"vendor/ngcc-opt-aarch64"/identity
    base.parent.mkdir()
    shutil.copytree(R/"vendor/ngcc-opt-aarch64"/identity,base)
base=lane/"candidate/project/vendor/ngcc-opt-aarch64"/identity
source=base/"glue"/parameter/"CryptHash_AlgorithmInstance.c"
text=source.read_text()
if lane.name.endswith("r23") and name in ("feilian512","feilian768"):
    # Start this assembly experiment from the exact pre-scalar glue.
    original_lane=lane.parent/f"{name}-breadth-r21"
    text=(original_lane/"installed/project/vendor/ngcc-opt-aarch64"/identity/"glue"/parameter/"CryptHash_AlgorithmInstance.c").read_text()
needle="""    uint8_t *padded = NULL;
    size_t padded_len = 0;
    size_t num_blocks = pad_message(msg, msg_bits, &padded, &padded_len);"""
replacement="""    /* One-block messages need no heap allocation. Preserve the supplied
       final byte, including unused bits, exactly as the submitted API does. */
    uint8_t short_block[BLOCK_BYTES] = {0};
    uint8_t *padded = NULL;
    size_t padded_len = 0;
    size_t num_blocks;
    if (msg_bits <= BLOCK_BITS) {
        size_t msg_bytes = (msg_bits + 7) / 8;
        if (msg_bytes) memcpy(short_block, msg, msg_bytes);
        padded = short_block;
        num_blocks = 1;
    } else {
        num_blocks = pad_message(msg, msg_bits, &padded, &padded_len);
    }"""
assert text.count(needle)==1
text=text.replace(needle,replacement)
assert text.count("    free(padded);")==1
text=text.replace("    free(padded);","    if (padded != short_block) free(padded);")
if lane.name.endswith("r22"):
    reference=R/"vendor/ngcc/hash-10/FEILIAN/Implementations/Reference_Implementation"/parameter/"CryptHash_AlgorithmInstance.c"
    original=reference.read_text()
    pattern=r"static void feilian_compress\(.*?\n\}"
    replacement=re.search(pattern,original,re.S)[0]
    text,count=re.subn(pattern,lambda m:replacement,text,flags=re.S)
    assert count==1
source.write_text(text)
if lane.name.endswith("r23"):
    assembly=base/"asm/permutation.S"
    lines=assembly.read_text().splitlines(keepends=True)
    changed=[]
    i=0
    layers=0
    while i<len(lines):
        if lines[i].startswith("    add v0.2d,"):
            a,b=lines[i:i+12],lines[i+12:i+24]
            assert a[-1].startswith("    add v0.2d,") and b[0].startswith("    add v1.2d,") and b[-1].startswith("    add v1.2d,")
            # Independent column pairs use separate temporary vectors.
            b=[line.replace("v28.","v8.").replace("v29.","v9.") for line in b]
            changed.extend(line for pair in zip(a,b) for line in pair)
            i+=24; layers+=1
        else:
            changed.append(lines[i]); i+=1
    assert layers==8
    assembly.write_text("".join(changed))
prior=lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
differences=[str(p.relative_to(base)) for p in base.rglob("*") if p.is_file() and p.read_bytes()!=(prior/p.relative_to(base)).read_bytes()]
assert set(differences)=={str(source.relative_to(base)),*({"asm/permutation.S"} if lane.name.endswith("r23") else set())}
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_functions=["feilian_hash_internal","feilian_compress"] if lane.name.endswith("r22") else ["feilian_hash_internal"],changed_files=differences,all_assembly_unchanged=not lane.name.endswith("r23"),
    other_parameter_sources_unchanged=True,source_sha256=sha(source)))
save(lane/"frozen-inputs.json",{"reference_receipt":sha(R/"vendor/ngcc/upstream.json"),"reference_root":str(R/"vendor/ngcc"),
    "sources":{str(p.relative_to(lane)):sha(p) for side in ("installed","candidate") for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    "note":"FEILIAN one-block stack padding; r22 restores exact submitted C compression, r23 interleaves independent assembly column pairs using separate v8/v9 temporaries. IV, counters, final-byte and public API unchanged. Short messages no longer depend on calloc success; no allocation failure injection."})
print("STAGED",name,str(lane),flush=True)
