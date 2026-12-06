"""Avoid CHIME full-block copies and zero-word absorption for partial tails."""
from next_pair import R


def source(width):
    assert width in (512, 1024)
    text = (R/f"vendor/ngcc-opt-aarch64/hash-26/glue/CHIME-{width}.c").read_text()
    gap = 0 if width == 512 else 1
    rounds = 15 if width == 512 else 20
    words = 8 if width == 512 else 7
    snapshot = "    s->C1[0] ^= 1;\n    p_state_t old = *s;\n" if width == 1024 else ""
    feedforward = "    feedforward_inner_1088(&old, s);\n" if width == 1024 else ""
    helper = f'''
static uint64_t *pqf_chime_fragment_word(p_state_t *s, unsigned j)
{{
    return j < 4 ? &s->A0[j] : &s->A1[j - 4 + {gap}];
}}

static void pqf_chime_fragment(p_state_t *s, const uint8_t *msg, unsigned rem)
{{
{snapshot}    unsigned words = rem / 64;
    for (unsigned j = 0; j < words; j++)
        *pqf_chime_fragment_word(s, j) ^= load64_le(msg + j * 8);
    uint8_t tail[8] = {{0}};
    unsigned bits = rem % 64;
    unsigned bytes = (bits + 7) / 8;
    if (bytes) memcpy(tail, msg + words * 8, bytes);
    if (bits % 8) tail[bits / 8] &= (uint8_t)(0xffu << (8 - bits % 8));
    tail[bits / 8] |= (uint8_t)(0x80u >> (bits % 8));
    *pqf_chime_fragment_word(s, words) ^= load64_le(tail);
    *pqf_chime_fragment_word(s, {words - 1}) ^= 1ULL << 56;
    p_pn(s, {rounds});
{feedforward}}}

'''
    marker = f"int chime_{width}_hash_bits("
    assert text.count(marker) == 1
    text = text.replace(marker, helper+marker)
    original = '''    uint8_t blk[64]={0};
    for (unsigned long long i=0;i<full;i++) {
        memcpy(blk,msg+i*rate,rate);
        pqf_chime_step(&s,blk,0);
    }
    memset(blk,0,sizeof(blk));'''
    replacement = f'''    for (unsigned long long i=0;i<full;i++)
        pqf_chime_step(&s,msg+i*rate,0);
    if (rem + 1 < rate_bits) {{
        pqf_chime_fragment(&s,full ? msg+full*rate : msg,rem);
        chime_{width}_extract_digest{width}(&s,digest);
        return 0;
    }}
    uint8_t blk[64]={{0}};
    memset(blk,0,sizeof(blk));'''
    assert text.count(original) == 1
    return text.replace(original, replacement)
