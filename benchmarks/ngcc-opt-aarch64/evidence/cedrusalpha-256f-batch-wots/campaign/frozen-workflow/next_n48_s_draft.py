"""Prepare isolated 384s kernels without staging descriptors or main sources."""
import re
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert name in ("cedrus384s", "alpha384s")
alpha = name.startswith("alpha")
identity = "sign-04" if alpha else "sign-03"
parameter = ("CEDRUSALPHA-" if alpha else "CEDRUSC-") + "384s"
headers = R / "vendor/ngcc" / identity / "Implementations/Reference_Implementation" / parameter
params = headers / "params" / ("params-cedrusa-sm3-384s.h" if alpha else "params-cedrusc-sm3-384s.h")
lengths = [int(v.strip()) for v in re.search(
    r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}", params.read_text())[1].split(",")]
chains = int(re.search(r"#define SPX_WOTS_LEN (\d+)", params.read_text())[1])
maximum = int(re.search(r"#define SPX_MAX_WOTS_W (\d+)", params.read_text())[1])
assert len(lengths) == chains and max(lengths) == maximum
assert (chains, maximum) == ((88, 22) if alpha else (94, 16))
source = H / ("alpha384f-draft/alpha384f_batch.c" if alpha else "cedrus384f-draft/cedrusc_batch.c")
stem = "alpha384s_batch" if alpha else "cedrusc_batch"
dest = H / (name + "-draft")
dest.mkdir()
text = source.read_text().replace("alpha384f", "alpha384s").replace(
    "Alpha384f", "Alpha384s").replace("CEDRUSC-384f", "CEDRUSC-384s")
text = text.replace("SPX_WOTS_LEN == 80 && SPX_MAX_WOTS_W == 30" if alpha else
                    "SPX_WOTS_LEN == 76 && SPX_MAX_WOTS_W == 32",
                    f"SPX_WOTS_LEN == {chains} && SPX_MAX_WOTS_W == {maximum}")
(dest / (stem + ".c")).write_text(text)
(dest / (stem + ".h")).write_text(source.with_suffix(".h").read_text().replace(
    "alpha384f", "alpha384s").replace("ALPHA384F", "ALPHA384S"))
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / (stem + ".c"),
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source),
    kernel_sha256=sha(dest / (stem + ".c")),
    parameter_header=str(params), parameter_header_sha256=sha(params),
    N=48, chains=chains, chain_lengths=lengths,
    effective_chain_lengths=lengths[::-1] if alpha else lengths,
    shared_assembly_unchanged=True,
    scope="N48 counter-XOF batching with 384s reference dimensions and retained leaf scheduler.",
    prerequisite="Independent guarded model and captured leaves; full API/KAT, three-way timing, ordinary rebuilds and actual workspace gate before publication."))
print("N48 S DRAFT COMPILED", name, flush=True)
