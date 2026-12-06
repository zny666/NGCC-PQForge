"""Prove XOF C tokens differ only by the PHO assembly declaration."""
import re
import sys
from next_pair import R,paths,save,sha

name = sys.argv[1]
identity,parameter,lane = paths(name)
original = R/"vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation"/parameter
base = lane/"candidate/project/vendor/ngcc-opt-aarch64"/identity
source = original/"CryptHash_AlgorithmInstance.c"
candidate = base/"glue"/parameter/"CryptHash_AlgorithmInstance.c"
before = source.read_bytes().decode("latin1")
after = candidate.read_text()
expected,n = re.subn(r"void pho_step\(u64 state\[25\]\)\s*\{.*?\n\}","void pho_step(u64 state[25]);",before,flags=re.S)
assert n==1
def tokens(text):
    return re.sub(r"\s+","",re.sub(r"//[^\n]*|/\*.*?\*/","",text,flags=re.S))
assert tokens(expected)==tokens(after)
assert (original/"CryptHash_AlgorithmInstance.h").read_bytes()==(base/"glue"/parameter/"CryptHash_AlgorithmInstance.h").read_bytes()
frozen = lane/"installed/project/vendor/ngcc-opt-aarch64"/identity/"asm/pho.S"
assert (base/"asm/pho.S").read_bytes()==frozen.read_bytes()==(R/"vendor/ngcc-opt-aarch64"/identity/"asm/pho.S").read_bytes()
save(lane/"source-preservation.json",dict(status="PASS",only_function_replaced="pho_step",
    comments_encoding_normalized=True,all_other_c_tokens_preserved=True,header_exact=True,assembly_unchanged=True,
    source_sha256=sha(source),candidate_sha256=sha(candidate),assembly_sha256=sha(base/"asm/pho.S")))
print(name,"source preservation PASS")
