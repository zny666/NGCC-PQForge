"""Frozen sparse Phoenix extension: existing fused SHAKE for three profiles."""
import shutil
import sys
import json
from next_pair import R, paths, sha, save

name = sys.argv[1]
identity, parameter, lane = paths(name)
assert name.startswith("phoenix")
lane.mkdir()
for side in ("installed", "candidate"):
    root = lane/side/"project"
    root.mkdir(parents=True)
    for folder in ("tools","src","include","cmake","tests","metadata"):
        shutil.copytree(R/folder, root/folder, ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
    shutil.copy2(R/"CMakeLists.txt", root/"CMakeLists.txt")
    (root/"vendor").mkdir()
    (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc", target_is_directory=True)
    base = root/"vendor/ngcc-opt-aarch64"/identity
    base.parent.mkdir()
    shutil.copytree(R/"vendor/ngcc-opt-aarch64"/identity, base)
    shutil.copytree(R/"vendor/ngcc-opt-aarch64/_shared/sm3",base.parent/"_shared/sm3")
base = lane/"candidate/project/vendor/ngcc-opt-aarch64"/identity
config = json.loads((base/"implementation.json").read_text())
enabled = ("Phoenix-SHAKE-128f","Phoenix-SHAKE-192f","Phoenix-SHAKE-384f")
for param in enabled:
    entry = config["overrides"][param]
    assert entry["add"] in ([],["asm/keccak.S"])
    assert entry["defines"] in ([],["-DPQF_PHOENIX_NO_CONTEXT_RESEED"]) if param=="Phoenix-SHAKE-128f" else not entry["defines"]
    entry["replace"].update({
        "hash_shake.c":"glue/phoenix-shake/hash.c",
        "fips202.c":"glue/phoenix-shake/fips202.c",
        "thash_shake_simple.c":"glue/phoenix-shake/thash.c"})
    entry["add"] = ["asm/keccak.S"]
    if param=="Phoenix-SHAKE-128f":
        entry["defines"] = ["-DPQF_PHOENIX_NO_CONTEXT_RESEED"]
save(base/"implementation.json", config)
compact = lane.name.endswith("r26")
if compact:
    assembly = base/"asm/keccak.S"
    text = assembly.read_text()
    old_chi = r"""    .macro chi a,b,c,d,e
    mov v25.16b, \a\().16b
    mov v26.16b, \b\().16b
    mov v27.16b, \c\().16b
    mov v28.16b, \d\().16b
    mov v29.16b, \e\().16b
    bcax \a\().16b, v25.16b, v27.16b, v26.16b
    bcax \b\().16b, v26.16b, v28.16b, v27.16b
    bcax \c\().16b, v27.16b, v29.16b, v28.16b
    bcax \d\().16b, v28.16b, v25.16b, v29.16b
    bcax \e\().16b, v29.16b, v26.16b, v25.16b
    .endm"""
    new_chi = r"""    /* Preserve the first two lanes; the remaining original lanes
       are consumed before their outputs replace them. */
    .macro chi a,b,c,d,e
    mov v25.16b, \a\().16b
    mov v26.16b, \b\().16b
    bcax \a\().16b, \a\().16b, \c\().16b, \b\().16b
    bcax \b\().16b, \b\().16b, \d\().16b, \c\().16b
    bcax \c\().16b, \c\().16b, \e\().16b, \d\().16b
    bcax \d\().16b, \d\().16b, v25.16b, \e\().16b
    bcax \e\().16b, \e\().16b, v26.16b, v25.16b
    .endm"""
    assert text.count(old_chi)==1
    text = text.replace(old_chi,new_chi)
    old_rho = r"""    .macro rho target, rotation
    mov v31.16b, \target\().16b
    xar \target\().2d, v30.2d, v29.2d, #(64-\rotation)
    mov v30.16b, v31.16b
    .endm"""
    new_rho = r"""    /* Alternate the two carry registers through the pi cycle. */
    .macro rho target, rotation, src, saved
    mov \saved\().16b, \target\().16b
    xar \target\().2d, \src\().2d, v29.2d, #(64-\rotation)
    .endm"""
    assert text.count(old_rho)==1
    text = text.replace(old_rho,new_rho)
    lines = text.splitlines(keepends=True)
    rotations = 0
    for i,line in enumerate(lines):
        if line.startswith("    rho v"):
            src,saved = ("v30","v31") if rotations%2==0 else ("v31","v30")
            lines[i]=line.rstrip("\n")+f",{src},{saved}\n"
            rotations+=1
    assert rotations==24
    assembly.write_text("".join(lines))
prior = lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
diffs = [str(p.relative_to(base)) for p in base.rglob("*")
         if p.is_file() and p.read_bytes()!=(prior/p.relative_to(base)).read_bytes()]
assert set(diffs)=={"implementation.json",*({"asm/keccak.S"} if compact else set())}
save(lane/"selection.json", {"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json", {
    "status":"PASS","changed_files":diffs,"enabled_profiles":enabled,
    "all_assembly_unchanged":not compact,"all_glue_sources_unchanged":True,
    "128f_context_reset_disabled":True,
    "promotion_requires_profiles":[*enabled,*(["Phoenix-SHAKE-256f"] if compact else [])],
    "compact_round_change":"Rho/pi alternating carry registers and chi preserving two lanes instead of five" if compact else None})
save(lane/"frozen-inputs.json", {
    "reference_receipt":sha(R/"vendor/ngcc/upstream.json"),
    "reference_root":str(R/"vendor/ngcc"),
    "sources":{str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
               for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    "note":"Reuse exact accepted fused Phoenix SHAKE glue. Enable only 128f/192f/384f; preserve 128f no-context-reset contract. r26 removes redundant rho/pi and chi register copies. Every affected profile (three in r25, four in r26) must pass before shared config/assembly promotion."})
print("STAGED",name,str(lane),flush=True)
