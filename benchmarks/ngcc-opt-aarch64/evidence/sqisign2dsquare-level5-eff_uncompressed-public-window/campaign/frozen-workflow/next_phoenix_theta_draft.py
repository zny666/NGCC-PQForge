"""Draft fused XAR/EOR3 theta from the already verified compact trial."""
from next_pair import H, paths, sha, save

_,_,lane=paths("phoenix128f")
assert lane.name.endswith("r26")
source=lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S"
old=r"""    .macro theta prev, next, a,b,c,d,e
    ushr v30.2d, \next\().2d, #63
    sli v30.2d, \next\().2d, #1
    eor v30.16b, v30.16b, \prev\().16b
    eor \a\().16b, \a\().16b, v30.16b
    eor \b\().16b, \b\().16b, v30.16b
    eor \c\().16b, \c\().16b, v30.16b
    eor \d\().16b, \d\().16b, v30.16b
    eor \e\().16b, \e\().16b, v30.16b
    .endm"""
new=r"""    /* v31 is zero through theta; fuse column parity into each lane. */
    .macro theta prev, next, a,b,c,d,e
    xar v30.2d, \next\().2d, v31.2d, #63
    eor3 \a\().16b, \a\().16b, v30.16b, \prev\().16b
    eor3 \b\().16b, \b\().16b, v30.16b, \prev\().16b
    eor3 \c\().16b, \c\().16b, v30.16b, \prev\().16b
    eor3 \d\().16b, \d\().16b, v30.16b, \prev\().16b
    eor3 \e\().16b, \e\().16b, v30.16b, \prev\().16b
    .endm
    movi v31.2d, #0"""
text=source.read_text()
assert text.count(old)==1
text=text.replace(old,new)
out=H/"phoenix-theta-draft"
out.mkdir(exist_ok=True)
(out/"keccak.S").write_text(text)
save(out/"draft-origin.json",dict(status="DRAFT_NOT_BUILT",source=str(source),source_sha256=sha(source),
    changed_scope="Theta only: XAR rotate plus EOR3 per output; one zero register per round.",
    instructions_saved_per_round=9,instructions_saved_per_permutation=216,
    prerequisites="Publish and actually rebuild all accepted r26 profiles before starting the next comparison; all four require same-batch current-versus-candidate measurements.",
    validation_required="Independent Keccak model, full incremental state, fused-entry alias/guards/ABI, 100 generated KAT, full API/DRNG, parent and workspace compiler closures."))
print("THETA DRAFT",out)
