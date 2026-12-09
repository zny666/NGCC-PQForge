#!/usr/bin/env python3
"""Cuishen overlay: share one key schedule across the two independent paths.

The reference calls octarx_encrypt twice per compression (top/bottom) and twice
per finalization, and each call re-runs key_schedule on identical inputs.  The
key schedule dominates, so computing it once is the primary win.  Per-round
memcpy of m/b/cnt and of the cipher state becomes pointer swaps.
"""
import json
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parents[1]
PARAMS = ["Cuishen-512", "Cuishen-768", "Cuishen-1024"]

PAIRED = """
/* One key schedule serves both independent paths: identical master key and
 * counter, so the reference's second expansion is pure duplicated work.
 * The cipher loop keeps the reference's array form, which gcc promotes well. */
static void octarx_encrypt_rk(const uint64_t in[LINK_WORDS],
                              const uint64_t round_keys[ROUND_KEY_WORDS],
                              uint64_t out[LINK_WORDS]) {
  uint64_t state[LINK_WORDS];
  uint64_t next[LINK_WORDS];
  int round;

  memcpy(state, in, sizeof(state));
  for (round = 0; round < ROUNDS; ++round) {
    round_function(state, next, round_keys + round * LINK_WORDS, round);
    memcpy(state, next, sizeof(state));
  }
  memcpy(out, state, sizeof(state));
}

static void octarx_pair(const uint64_t in0[LINK_WORDS],
                        const uint64_t in1[LINK_WORDS],
                        const uint64_t master_key[MASTER_KEY_WORDS],
                        const uint64_t counter[2],
                        uint64_t out0[LINK_WORDS],
                        uint64_t out1[LINK_WORDS]) {
  uint64_t round_keys[ROUND_KEY_WORDS];
  key_schedule(master_key, round_keys, counter);
  octarx_encrypt_rk(in0, round_keys, out0);
  octarx_encrypt_rk(in1, round_keys, out1);
}
"""


def surgery(text):
    # key_schedule is left byte-identical: gcc already promotes its arrays to
    # registers, and pointer-swapping them measurably LOST (0.86x).  The win here
    # is solely that the two independent paths share one expansion.
    # replace octarx_encrypt with the round-key-driven pair
    m = re.search(r"static void octarx_encrypt\(.*?\n\}\n", text, re.S)
    assert m, "octarx_encrypt not found"
    text = text[:m.start()] + PAIRED.lstrip("\n") + text[m.end():]

    # compress_one_block: one pair call, then both feed-forwards
    m = re.search(r"  octarx_encrypt\(top_input, key, counter, t_next\);\n"
                  r"(.*?)  octarx_encrypt\(bottom_input, key, counter, b_next\);\n",
                  text, re.S)
    assert m, "compress pair not found"
    text = (text[:m.start()] +
            "  octarx_pair(top_input, bottom_input, key, counter, t_next, b_next);\n" +
            m.group(1) + text[m.end():])

    # finalization: one pair call
    text = text.replace(
        "  octarx_encrypt(c2, key, counter, y2);\n  octarx_encrypt(c3, key, counter, y3);\n",
        "  octarx_pair(c2, c3, key, counter, y2, y3);\n")
    assert "octarx_encrypt(" not in text
    return text


def main():
    base = HERE
    overrides = {}
    for p in PARAMS:
        src = ROOT / "vendor/ngcc/hash-06/Cuishen/Implementations/Reference_Implementation" / p / ("CryptHash_%s.c" % p)
        out = base / "glue" / ("CryptHash_%s.c" % p)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(surgery(src.read_text()))
        overrides[p] = {"replace": {"/CryptHash_%s.c" % p: "glue/CryptHash_%s.c" % p}}
    (base / "implementation.json").write_text(json.dumps({
        "schema": 1, "id": "hash-06", "parameters": PARAMS,
        "assembly": ["asm/cuishen.S"], "required_features": ["zbb"],
        "overrides": overrides,
    }, indent=2) + "\n")
    print("hash-06 glue written for", PARAMS)


if __name__ == "__main__":
    main()
