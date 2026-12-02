#!/usr/bin/env python3
"""Apply Garnet's specified full-state Davies–Meyer absorbing update."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

from repair_garnet_reference_profile import PIN
from repair_sqi_cleanup import transform_function


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or hashlib.sha256(a.archive.read_bytes()).hexdigest() != PIN:
        p.error("provide the pinned archive and a fresh repair ledger")
    relative = ("Garnet/Implementations/API_CryptHash/Implementations/"
                "Reference_Implementation/Garnet/Garnet_1024.c")
    path = a.source / "hash-11" / relative
    before = path.read_bytes()
    with zipfile.ZipFile(a.archive) as archive:
        if before != archive.read(relative):
            raise ValueError("subject differs from pinned original Garnet source")
    def body(text):
        declaration = "struct  garnet_u128_t msg[7] = { 0 }, cap[9] = {0}, msglen;"
        permutation = "for (j = 0; j < 12; j++)permutation_p_4x4_st(state, zero_key, j);"
        if (text.count(declaration) != 1 or text.count(permutation) != 2 or
                text.count("keep_capacity5_4x4_st(state, cap);") != 2 or
                text.count("absorb_capacity5_4x4_st(state, cap);") != 2):
            raise ValueError("absorbing source layout differs")
        text = text.replace(declaration, declaration +
                            "\n     struct garnet_u128_t previous[STATE_4x4];")
        text = text.replace("keep_capacity5_4x4_st(state, cap);", "")
        text = text.replace(permutation,
                            "memcpy(previous, state, sizeof(previous));\n         " + permutation)
        for old in (
            "absorb_message5_4x4_st(state, msg);\n         absorb_capacity5_4x4_st(state, cap);",
            "absorb_message5_4x4_st(state, msg);//sponge-dm\n     absorb_capacity5_4x4_st(state, cap);",
        ):
            if text.count(old) != 1:
                raise ValueError("feed-forward source layout differs")
            text = text.replace(old,
                "/* S_next = P(X) XOR X, where X = S XOR injected message. */\n"
                "         for (unsigned word = 0; word < STATE_4x4; ++word)\n"
                "             state[word] = xor128(state[word], previous[word]);")
        return text
    after = transform_function(before.decode().replace("\r\n", "\n"),
                               "Garnet_1024", body).encode()
    a.output.mkdir(parents=True)
    (a.output / "before.Garnet_1024.c").write_bytes(before)
    path.write_bytes(after)
    (a.output / "ledger.json").write_text(json.dumps({
        "kind": "specification-full-state-davies-meyer-repair",
        "source_archive_sha256": PIN,
        "basis": "Garnet specification page 10: X=S XOR I_r(M), S_next=P_b(X) XOR X",
        "api_labels": ["Garnet_1024", "Garnet_1024_DM4x4"],
        "published_expectations_retained_separately": True,
        "changes": [{"path": "hash-11/" + relative,
                     "before_sha256": hashlib.sha256(before).hexdigest(),
                     "after_sha256": hashlib.sha256(after).hexdigest()}],
    }, indent=2) + "\n")
    print("Repaired both full-block and padded-final-block full-state feed-forward")


if __name__ == "__main__":
    main()
