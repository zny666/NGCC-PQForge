"""Isolated LLH96/128 direct blocks, exact submitted bit wrappers retained."""
import json
import re
import shutil
import sys
from next_pair import H, R, C, save, sha
from next_small_hash_trial import HashTrial
from next_hash_trial_verify import prepare, verify, kat
from next_llh_wide_model import digest

PARAMETERS = ("LLH-768", "LLH-1024")
TRIAL = HashTrial("hash-16", PARAMETERS, C/"llh-wide-direct-r81",
                  C/"llh256-breadth-r20", __file__)
HELPERS = (H/"next_hash_trial_verify.py", H/"next_llh_wide_model.py")

def setup():
    changes, constants = {}, {}
    for parameter in PARAMETERS:
        width = int(parameter.split("-")[1])//8
        relative = "vendor/ngcc-opt-aarch64/hash-16/"+parameter+"/llh_core.c"
        original = (R/relative).read_text()
        reference = R/"vendor/ngcc/hash-16/Implementations/Reference_Implementation"/parameter/"llh_core.c"
        # Reference directory is resolved by exact filename, never guessed.
        matches = list((R/"vendor/ngcc/hash-16").rglob(parameter+"/llh_core.c"))
        assert len(matches) == 1, matches
        ref = matches[0].read_text()
        sigma = list(map(int, re.search(r"SIGMA\[ROWS\]\s*=\s*\{([^}]+)", ref).group(1).replace(",", " ").split()))
        if width == 96:
            pairs = re.findall(r"\{0x([0-9A-Fa-f]+)u,\s*0x([0-9A-Fa-f]+)ull\}", ref)
            rc = [(int(a,16)<<64)|int(b,16) for a,b in pairs]
        else:
            pairs = re.findall(r"X\(([0-9A-Fa-f]{16}),\s*([0-9A-Fa-f]{16})\)", ref)
            rc = [(int(a,16)<<64)|int(b,16) for a,b in pairs]
        assert len(sigma) == 24 and len(rc) == 8+(width//32)*8
        constants[parameter] = {"sigma": sigma, "rc": rc,
                                "reference_path": str(matches[0]), "reference_sha256": sha(matches[0])}
        old = """void hash(const uint8_t *msg, size_t msg_len, uint8_t *out)
{
    HashCtx ctx;

    hash_init(&ctx, (uint64_t)msg_len * 8ULL);
    hash_absorb(&ctx, msg, msg_len);
    hash_final(&ctx, out);
}
"""
        init = "(word_t){0u, msg_len_bits}" if width == 96 else "(__uint128_t)msg_len_bits"
        new = """void hash(const uint8_t *msg, size_t msg_len, uint8_t *out)
{
    HashCtx ctx;
    const uint64_t msg_len_bits = (uint64_t)msg_len * 8ULL;
    memset(&ctx.state, 0, sizeof(ctx.state));
    ctx.state.row[23] = """+init+""";
    while (msg_len >= RATE_BYTES) {
        hash_process_block(&ctx, msg);
        msg += RATE_BYTES;
        msg_len -= RATE_BYTES;
    }
    if (msg_len != 0) {
        uint8_t final_block[RATE_BYTES];
        memcpy(final_block, msg, msg_len);
        memset(final_block + msg_len, 0xFF, RATE_BYTES - msg_len);
        hash_process_block(&ctx, final_block);
    }
    permutation(&ctx.state);
    squeeze_rate(&ctx.state, out);
}
"""
        assert original.count(old) == 1
        changes[relative] = (original, original.replace(old,new))
    TRIAL.stage(changes)
    save(TRIAL.lane/"oracle-constants.json", constants)
    save(TRIAL.lane/"extra-helper-freeze.json",
         {str(p):sha(p) for p in (*HELPERS, TRIAL.lane/"oracle-constants.json")})
    for p in HELPERS:
        shutil.copy2(p, TRIAL.lane/p.name)

def cohort():
    TRIAL.frozen()
    for path,value in json.loads((TRIAL.lane/"extra-helper-freeze.json").read_text()).items():
        assert sha(path) == value
    constants = json.loads((TRIAL.lane/"oracle-constants.json").read_text())
    prepare(TRIAL)
    decisions = {}
    for parameter in PARAMETERS:
        cfg = constants[parameter]
        assert sha(cfg["reference_path"]) == cfg["reference_sha256"]
        width = int(parameter.split("-")[1])//8
        (TRIAL.lane/parameter).mkdir()
        for side in ("current","candidate"):
            TRIAL.build(parameter,side)
        oracle = lambda message,bits: digest(message,bits,width,cfg)
        fingerprints = verify(TRIAL,parameter,oracle,width*8,width*8)
        for side in ("reference","current","candidate"):
            kat(TRIAL,parameter,side)
        promote = TRIAL.timing(parameter,fingerprints)
        decisions[parameter] = "PROMOTE" if promote else "HOLD"
        if promote:
            TRIAL.build(parameter,"parent")
            assert verify(TRIAL,parameter,oracle,width*8,width*8,"parent") == fingerprints
            kat(TRIAL,parameter,"parent")
    TRIAL.frozen()
    save(TRIAL.lane/"cohort-completed.json", {"status":"PASS","decisions":decisions,
                                            "publication_pending":True})
    print("LLH WIDE COHORT FINISHED", decisions, flush=True)

if __name__ == "__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
