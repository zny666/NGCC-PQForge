"""Retain the exact full-batch path while adding staged partial-lane execution."""
import json
import shutil
from next_pair import H,R,sha,save,run

for variant in ("160s","256s"):
    source=H/f"cedrus{variant}-draft/cedrusc_batch.c"
    dest=H/f"cedrus{variant}-partial-draft"
    fixed="hash72x4" if variant=="160s" else "hash96x4"
    path=dest/"cedrusc_batch.c"
    text=path.read_text()
    initial=dest/"initial-staged-full-batch"
    initial.mkdir()
    shutil.copy2(path,initial/path.name)
    for filename in ("shape-compile.log","shape-compile.command.json","shape-compile.exit.json","draft-origin.json"):
        shutil.copy2(dest/filename,initial/filename)
    original=source.read_text()
    for function in ("prf_prepared","thash_prepared"):
        begin=original.index("static void "+function)
        start=original.index("    if (count == 4) {",begin)
        stop=original.index("    } else {",start)
        body=original[start:stop]
        begin=text.index("static void "+function)
        position=text.index("    if (count > 1) {",begin)
        text=text[:position]+body+"    } else if (count > 1) {"+text[position+len("    if (count > 1) {"):]
    path.write_text(text)
    assert text.count("    if (count == 4) {")==2
    assert text.count("    } else if (count > 1) {")==2
    headers=R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation"/f"CEDRUSC-{variant}"
    run(dest,"fastpath-shape-compile",["clang","-O2","-std=gnu11","-fPIC",
        "-I"+str(headers),"-I"+str(dest),"-c",path,"-o",dest/"fastpath-kernel.o"])
    origin=json.loads((dest/"draft-origin.json").read_text())
    origin.update(kernel_sha256=sha(path),full_batch_original_path_preserved=True,
        initial_copy_staging_preserved="initial-staged-full-batch",
        changed_scope="Vectorize counts 2 and 3 using staged inactive lanes; preserve exact full-batch and singleton code paths.")
    save(dest/"draft-origin.json",origin)
    print("PARTIAL-BATCH ORIGINAL FAST PATH RESTORED",variant,flush=True)
