"""Stage one XOF parameter from its actual X86 reference, preserving all else."""
import json
from pathlib import Path
import re
import shutil
import sys
from next_pair import R, paths, sha, save

name = sys.argv[1]
identity,parameter,lane = paths(name)
assert name.startswith("thunderxof")
repair = len(sys.argv)>2 and sys.argv[2]=="normalize"
if not repair:
    lane.mkdir()
for side in ("installed","candidate"):
    if repair: break
    root = lane / side / "project"
    root.mkdir(parents=True)
    for folder in ("tools","src","include","cmake","tests","metadata"):
        shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
    shutil.copy2(R/"CMakeLists.txt",root/"CMakeLists.txt")
    (root/"vendor").mkdir()
    (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
    base = root/"vendor/ngcc-opt-aarch64"/identity
    base.parent.mkdir()
    shutil.copytree(R/"vendor/ngcc-opt-aarch64"/identity,base)
base = lane/"candidate/project/vendor/ngcc-opt-aarch64"/identity
reference = R/"vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation"/parameter
text = (reference/"CryptHash_AlgorithmInstance.c").read_bytes()
rot = re.search(rb"pho_rotc\[25\]\s*=\s*\{(.*?)\};",text,re.S)[1]
rot = re.sub(rb"//[^\n]*",b"",rot)
assert list(map(int,re.findall(rb"\b\d+\b",rot)))==[45,33,13,1,27,40,52,19,47,9,34,5,0,2,37,48,30,61,8,38,6,18,49,17,43]
pattern = rb"void pho_step\(u64 state\[25\]\)\s*\{.*?\n\}"
text,count = re.subn(pattern,b"void pho_step(u64 state[25]);",text,flags=re.S)
assert count==1
copy_pattern = rb"static void copy_bits_msb\(.*?\n\}"
old_copy = re.search(copy_pattern,text,re.S)[0]
replacement = b'''static void copy_bits_msb(unsigned char *dst, unsigned long long dst_bit_offset,
                          const unsigned char *src, unsigned int bit_len) {
    /* Squeeze chunks start at whole bytes. Copy complete bytes directly;
       retain the reference masking for partial bytes and unaligned offsets. */
    if ((dst_bit_offset & 7U) == 0) {
        unsigned int whole = bit_len / 8;
        unsigned int tail = bit_len & 7U;
        unsigned char *out = dst + dst_bit_offset / 8;
        if (whole) memcpy(out, src, whole);
        if (tail) {
            unsigned char mask = (unsigned char)(0xffU << (8U - tail));
            out[whole] = (unsigned char)((out[whole] & (unsigned char)~mask) |
                                        (src[whole] & mask));
        }
        return;
    }
    for (unsigned int bit = 0; bit < bit_len; bit++) {
        unsigned char src_bit = (unsigned char)((src[bit / 8] >> (7 - (bit % 8))) & 1U);
        unsigned long long dst_bit = dst_bit_offset + bit;
        unsigned char mask = (unsigned char)(1U << (7 - (dst_bit % 8)));
        if (src_bit) dst[dst_bit / 8] |= mask;
        else dst[dst_bit / 8] &= (unsigned char)~mask;
    }
}'''
text,count = re.subn(copy_pattern,lambda m:replacement,text,flags=re.S)
assert count==1
dest = base/"glue"/parameter
dest.mkdir(exist_ok=repair)
# Mixed legacy comment encoding is normalized; C tokens remain ASCII unchanged.
(dest/"CryptHash_AlgorithmInstance.c").write_text(text.decode("latin1"))
shutil.copy2(reference/"CryptHash_AlgorithmInstance.h",dest/"CryptHash_AlgorithmInstance.h")
config = json.loads((base/"implementation.json").read_text())
if not repair:
    assert parameter not in config["parameters"]
    config["parameters"].append(parameter)
config["overrides"][parameter]={"replace":{"CryptHash_AlgorithmInstance.c":f"glue/{parameter}/CryptHash_AlgorithmInstance.c"}}
save(base/"implementation.json",config)
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"frozen-inputs.json",{"reference_receipt":sha(R/"vendor/ngcc/upstream.json"),
    "reference_root":str(R/"vendor/ngcc"),"sources":{str(p.relative_to(lane)):sha(p) for side in ("installed","candidate") for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    "note":"pho_step replaced by accepted asm/pho.S; copy_bits_msb copies complete aligned bytes directly and preserves tail bits; padding and squeeze transitions unchanged."})
def tokens(value):
    return re.sub(rb"\s+",b"",re.sub(rb"//[^\n]*|/\*.*?\*/",b"",value,flags=re.S))
original = (reference/"CryptHash_AlgorithmInstance.c").read_bytes()
expected = re.sub(pattern,b"void pho_step(u64 state[25]);",original,flags=re.S)
expected = re.sub(copy_pattern,lambda m:replacement,expected,flags=re.S)
assert tokens(expected)==tokens((dest/"CryptHash_AlgorithmInstance.c").read_bytes())
save(lane/"source-preservation.json",dict(status="PASS",changed_functions=["pho_step","copy_bits_msb"],
    all_other_c_tokens_preserved=True,header_exact=sha(reference/"CryptHash_AlgorithmInstance.h")==sha(dest/"CryptHash_AlgorithmInstance.h"),
    assembly_unchanged=sha(base/"asm/pho.S")==sha(R/"vendor/ngcc-opt-aarch64/hash-33/asm/pho.S"),
    source_sha256=sha(reference/"CryptHash_AlgorithmInstance.c"),candidate_sha256=sha(dest/"CryptHash_AlgorithmInstance.c")))
print(json.dumps(dict(name=name,status="STAGED",lane=str(lane))))
