"""Build final Cuishen key words directly, with exact partial-byte bounds."""
from next_pair import R


def source(width):
    assert width in (512, 768, 1024)
    text = (R/f"vendor/ngcc-opt-aarch64/hash-06/glue/Cuishen-{width}.c").read_text()
    declaration = "  unsigned char tail_bytes[(MASTER_KEY_WORDS - 2 * LINK_WORDS) * 8];\n"
    assert text.count(declaration) == 1
    text = text.replace(declaration, "")
    old = """  memset(tail_bytes, 0, sizeof(tail_bytes));
  if (tail_msg_bits != 0ULL) {
    copy_partial_bits(tail_bytes, tail_msg, tail_msg_bits);
  }
  for (i = 0; i < MASTER_KEY_WORDS - 2 * LINK_WORDS; ++i) {
    key[2 * LINK_WORDS + i] = load64_be(tail_bytes + 8 * i);
  }"""
    new = """  /* Read only complete words; assemble the final partial word in order. */
  const unsigned tail_words = (unsigned)(tail_msg_bits / 64ULL);
  const unsigned tail_bits = (unsigned)(tail_msg_bits % 64ULL);
  for (i = 0; i < (int)tail_words; ++i)
    key[2 * LINK_WORDS + i] = load64_be(tail_msg + 8 * i);
  if (tail_bits) {
    const unsigned char *part = tail_msg + 8 * tail_words;
    uint64_t word = 0;
    for (unsigned j = 0; j < tail_bits / 8; ++j)
      word |= (uint64_t)part[j] << (56 - 8 * j);
    if (tail_bits % 8)
      word |= (uint64_t)(part[tail_bits / 8] & (0xffu << (8 - tail_bits % 8)))
              << (56 - 8 * (tail_bits / 8));
    key[2 * LINK_WORDS + i++] = word;
  }
  for (; i < MASTER_KEY_WORDS - 2 * LINK_WORDS; ++i)
    key[2 * LINK_WORDS + i] = 0;"""
    assert text.count(old) == 1
    return text.replace(old, new)
