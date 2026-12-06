"""Draft safe four-lane execution for two- and three-message partial batches."""
from next_pair import H,R,sha,save,run

for variant in ("160s","256s"):
    source=H/f"cedrus{variant}-draft/cedrusc_batch.c"
    text=source.read_text()
    fixed="hash72x4" if variant=="160s" else "hash96x4"
    old=f'''    if (count == 4) {{
        unsigned char value[4][SPX_N];
        for (unsigned lane = 0; lane < 4; ++lane)
            memcpy(value[lane], ctx->sk_seed, SPX_N);
        {fixed}(result, addr, value, ctx);'''
    new=f'''    if (count > 1) {{
        uint32_t addresses[4][8] = {{{{0}}}};
        unsigned char value[4][SPX_N];
        memcpy(addresses, addr, count*sizeof(addresses[0]));
        for (unsigned lane = 0; lane < 4; ++lane)
            memcpy(value[lane], ctx->sk_seed, SPX_N);
        {fixed}(result, addresses, value, ctx);'''
    assert text.count(old)==1
    text=text.replace(old,new)
    old=f'''    if (count == 4) {{
        {fixed}(result, addr, in, ctx);'''
    new=f'''    if (count > 1) {{
        uint32_t addresses[4][8] = {{{{0}}}};
        unsigned char value[4][SPX_N] = {{{{0}}}};
        memcpy(addresses, addr, count*sizeof(addresses[0]));
        memcpy(value, in, count*SPX_N);
        {fixed}(result, addresses, value, ctx);'''
    assert text.count(old)==1
    text=text.replace(old,new)
    dest=H/f"cedrus{variant}-partial-draft"
    dest.mkdir()
    (dest/"cedrusc_batch.c").write_text(text)
    (dest/"cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
    headers=R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation"/f"CEDRUSC-{variant}"
    run(dest,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
        "-I"+str(headers),"-I"+str(dest),"-c",dest/"cedrusc_batch.c","-o",dest/"kernel.o"])
    save(dest/"draft-origin.json",dict(status="DRAFT_COMPILED_NOT_VERIFIED",
        source=str(source),source_sha256=sha(source),kernel_sha256=sha(dest/"cedrusc_batch.c"),
        changed_scope="Vectorize active counts 2 and 3 with zero-filled inactive lanes. Count 1 retains scalar path; scheduler and SM3 compressor unchanged.",
        prerequisites="Accept and actually verify original s-profile kernel first, then independent batch guards/aliases, full leaf/API/KAT, parent/main rebuilds and same-batch incremental timing."))
    print("PARTIAL-BATCH DRAFT COMPILED",variant,flush=True)
