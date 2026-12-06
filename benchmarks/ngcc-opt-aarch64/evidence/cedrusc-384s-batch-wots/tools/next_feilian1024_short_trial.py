"""Reuse the proved FEILIAN512/768 one-block fast path at width1024."""
import json
import shutil
import sys
from next_pair import H, R, C, save, sha
from next_small_hash_trial import HashTrial
from next_hash_trial_verify import prepare, verify, kat
from next_feilian_model import digest

PARAMETER = "FEILIAN1024"
TRIAL = HashTrial("hash-10", (PARAMETER,), C/"feilian1024-short-r80", C/"feilian512-breadth-r23", __file__)
HELPERS = (H/"next_hash_trial_verify.py", H/"next_feilian_model.py")


def setup():
    relative = "vendor/ngcc-opt-aarch64/hash-10/glue/FEILIAN1024/CryptHash_AlgorithmInstance.c"
    original = (R/relative).read_text()
    prefix = """    uint8_t *padded = NULL;
    size_t padded_len = 0;
    size_t num_blocks = pad_message(msg, msg_bits, &padded, &padded_len);
"""
    replacement = """    /* Preserve every supplied byte, including the unused tail bits,
       as the submitted API does. One-block messages need no allocation. */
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
    }
"""
    assert original.count(prefix) == original.count("    free(padded);") == 1
    candidate = original.replace(prefix, replacement).replace(
        "    free(padded);", "    if (padded != short_block) free(padded);")
    TRIAL.stage({relative: (original, candidate)})
    save(TRIAL.lane/"extra-helper-freeze.json", {str(p): sha(p) for p in HELPERS})
    for path in HELPERS:
        shutil.copy2(path, TRIAL.lane/path.name)


def cohort():
    TRIAL.frozen()
    extra = json.loads((TRIAL.lane/"extra-helper-freeze.json").read_text())
    for path, value in extra.items():
        assert sha(path) == value
    prepare(TRIAL)
    (TRIAL.lane/PARAMETER).mkdir()
    for side in ("current", "candidate"):
        TRIAL.build(PARAMETER, side)
    oracle = lambda message, bits: digest(message, bits, 1024)
    fingerprints = verify(TRIAL, PARAMETER, oracle, 1024, 1024, truncation=True)
    for side in ("reference", "current", "candidate"):
        kat(TRIAL, PARAMETER, side)
    promote = TRIAL.timing(PARAMETER, fingerprints)
    if promote:
        TRIAL.build(PARAMETER, "parent")
        assert verify(TRIAL, PARAMETER, oracle, 1024, 1024, "parent", True) == fingerprints
        kat(TRIAL, PARAMETER, "parent")
    TRIAL.frozen()
    save(TRIAL.lane/"cohort-completed.json", {
        "status": "PASS", "parameters": [PARAMETER], "decision": "PROMOTE" if promote else "HOLD",
        "publication_pending": True})
    print("FEILIAN1024 SHORT COHORT FINISHED", "PROMOTE" if promote else "HOLD", flush=True)


if __name__ == "__main__":
    {"setup": setup, "cohort": cohort}[sys.argv[1]]()
