#!/usr/bin/env python3
"""Restore Phoenix MGF1's zero-based counter for the six scalar SM3 instances."""
import argparse
import hashlib
import json
from pathlib import Path

from repair_sqi_cleanup import replace_once


OLD = """    /* Use pseudoXOF from auxfunc.c for arbitrary length output (supports any length) */
    pseudoXOF(outlen * 8, in, inlen * 8, out);"""
NEW = """    /* Author vectors use MGF1-SM3: SM3(input || I2OSP(counter, 4)),
       starting at zero. ICCS pseudoXOF starts at one and is a different stream. */
    uint8_t prefix[40], state[40], tail[68], digest[32];
    size_t remainder = inlen % SPX_SM3_BLOCK_BYTES;
    uint32_t counter = 0;
    sm3_inc_init(prefix);
    sm3_inc_blocks(prefix, in, inlen / SPX_SM3_BLOCK_BYTES);
    memcpy(tail, in + inlen - remainder, remainder);
    while (outlen) {
        size_t take = outlen < sizeof(digest) ? outlen : sizeof(digest);
        tail[remainder] = (uint8_t)(counter >> 24);
        tail[remainder + 1] = (uint8_t)(counter >> 16);
        tail[remainder + 2] = (uint8_t)(counter >> 8);
        tail[remainder + 3] = (uint8_t)counter;
        memcpy(state, prefix, sizeof(state));
        sm3_inc_finalize(digest, state, tail, remainder + 4);
        memcpy(out, digest, take);
        out += take;
        outlen -= take;
        ++counter;
    }"""


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--author-legacy-profile", action="store_true",
                   help="Isolated compatibility trial for the old 192s/256s author vectors")
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh repair receipt directory")
    root = a.source.resolve()
    base = root / "sign-19/Implementations and Test_Vectors/Implementations/Reference_Implementation"
    pending = []
    for level in ("128s", "128f", "192s", "192f", "256s", "256f"):
        path = base / f"Phoenix-SM3-{level}/sm3_drng.c"
        before = path.read_bytes()
        after = replace_once(before.decode(), OLD, NEW).encode()
        pending.append((path, before, after))
    if a.author_legacy_profile:
        for level in ("192s", "256s"):
            path = base / f"Phoenix-SM3-{level}/params/params-phoenix-sm3-{level}.h"
            before = path.read_bytes()
            text = replace_once(before.decode(), "#define SPX_GWOTS_CHECKSUM_W 32",
                                "#define SPX_GWOTS_CHECKSUM_W 16")
            text = replace_once(text, "#define SPX_GWOTS_CHECKSUM_LOGW 5",
                                "#define SPX_GWOTS_CHECKSUM_LOGW 4")
            if level == "192s":
                text = replace_once(text, "#define SPX_TFORS_SIG_MAX 5274",
                                    "#define SPX_TFORS_SIG_MAX 5298")
            pending.append((path, before, text.encode()))
    changes = []
    for path, before, after in pending:
        relative = path.relative_to(root)
        backup = a.output / "before" / relative
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        path.write_bytes(after)
        reason = ("Restore zero-based MGF1 counter identified by all 60 author TFORS records"
                  if path.suffix == ".c" else
                  "Isolated legacy-vector compatibility profile; differs from the published checksum width")
        changes.append({"path": str(relative), "reason": reason,
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(after).hexdigest()})
    (a.output / "ledger.json").write_text(json.dumps({
        "author_legacy_profile": a.author_legacy_profile, "changes": changes}, indent=2) + "\n")
    print("Updated six scalar SM3 MGF1 functions; wide-node parameters remain guarded")


if __name__ == "__main__":
    main()
