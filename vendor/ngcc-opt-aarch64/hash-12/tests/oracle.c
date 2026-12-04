#include "oracle.h"

const uint64_t iphe_constants[26] = {
    UINT64_C(0x243f6a8885a308d3), UINT64_C(0x13198a2e03707344),
    UINT64_C(0xa4093822299f31d0), UINT64_C(0x082efa98ec4e6c89),
    UINT64_C(0x452821e638d01377), UINT64_C(0xbe5466cf34e90c6c),
    UINT64_C(0xc0ac29b7c97c50dd), UINT64_C(0x3f84d5b5b5470917),
    UINT64_C(0x9216d5d98979fb1b), UINT64_C(0xd1310ba698dfb5ac),
    UINT64_C(0x2ffd72dbd01adfb7), UINT64_C(0xb8e1afed6a267e96),
    UINT64_C(0xba7c9045f12c7f99), UINT64_C(0x24a19947b3916cf7),
    UINT64_C(0x0801f2e2858efc16), UINT64_C(0x636920d871574e69),
    UINT64_C(0xa458fea3f4933d7e), UINT64_C(0x0d95748f728eb658),
    UINT64_C(0x718bcd5882154aee), UINT64_C(0x7b54a41dc25a59b5),
    UINT64_C(0x9c30d5392af26013), UINT64_C(0xc5d1b023286085f0),
    UINT64_C(0xca417918b8db38ef), UINT64_C(0x8e79dcb0603a180e),
    UINT64_C(0x6c9e0e8bb01e8a3e), UINT64_C(0xd71577c1bd314b27)
};

/* Bitwise ripple carry and bit placement avoid native ADD/rotate semantics. */
static uint64_t bit_add(uint64_t a, uint64_t b)
{
    uint64_t out = 0;
    unsigned carry = 0;
    for (unsigned i = 0; i < 64; ++i) {
        unsigned x = (unsigned)((a >> i) & 1);
        unsigned y = (unsigned)((b >> i) & 1);
        out |= (uint64_t)(x ^ y ^ carry) << i;
        carry = (x & y) | (carry & (x ^ y));
    }
    return out;
}

static uint64_t bit_xor(uint64_t a, uint64_t b)
{
    uint64_t out = 0;
    for (unsigned i = 0; i < 64; ++i)
        out |= (uint64_t)(((a >> i) & 1) != ((b >> i) & 1)) << i;
    return out;
}

static uint64_t bit_shift(uint64_t x, unsigned n)
{
    uint64_t out = 0;
    for (unsigned i = n; i < 64; ++i)
        out |= ((x >> (i - n)) & 1) << i;
    return out;
}

static uint64_t bit_rotate(uint64_t x, unsigned n)
{
    uint64_t out = 0;
    for (unsigned i = 0; i < 64; ++i)
        out |= ((x >> i) & 1) << ((i + n) & 63);
    return out;
}

static uint64_t combine(uint64_t a, uint64_t b, int use_xor, int boolean)
{
    if (boolean)
        return use_xor ? bit_xor(a, b) : bit_add(a, b);
    return use_xor ? a ^ b : a + b;
}

/* Bottom-up reduction; assembly uses register frontiers and hard-coded maps. */
void iphe_oracle(uint64_t x[32], const uint64_t c[26],
                 unsigned rounds, int boolean)
{
    if (rounds > 5)
        return;
    for (unsigned r = 0; r < rounds; ++r) {
        for (unsigned stage = 0; stage < 5; ++stage) {
            unsigned g = 2U << stage;
            uint64_t y[32];
            for (unsigned j = 0; j < 32; j += g) {
                uint64_t t = combine(c[j / g], c[16 + stage], 1, boolean);
                x[j] = combine(x[j], combine(t, c[21 + r], 1, boolean),
                               1, boolean);
            }
            for (unsigned j = 0; j < 32; j += g) {
                uint64_t tree[32];
                unsigned l = j, k = 32;
                for (unsigned n = 0; n < g; ++n)
                    tree[n] = x[j + n];
                for (unsigned half = 1; half < g; half *= 2)
                    for (unsigned n = 0; n < g; n += 2 * half)
                        tree[n] = combine(tree[n], tree[n + half],
                                          (half & 10) != 0, boolean);
                while (k > (l | g)) {
                    k >>= 1;
                    l ^= k;
                }
                for (unsigned n = 0; n < g; ++n) {
                    uint64_t shifted = boolean ? bit_shift(tree[0], n + 1)
                                               : tree[0] << (n + 1);
                    uint64_t scale = combine(tree[0], shifted, 0, boolean);
                    y[l + n] = combine(x[l + n], scale, n != 0, boolean);
                }
            }
            for (unsigned j = 0; j < 32; ++j) {
                unsigned n = (7 * j % 32) + 16;
                uint64_t v = boolean ? bit_rotate(y[j], n)
                                    : (y[j] << n) | (y[j] >> (64 - n));
                x[j / 2 + (j % 2) * 16] = v;
            }
        }
    }
}

/* Message bits are loaded individually, MSB first, without reverse8/padding
 * buffers. Both pad bits, capacity feed-forward and LE output are explicit.
 */
int iphe_oracle_hash(int bits, const unsigned char *msg, size_t msg_bits,
                     unsigned char *out)
{
    uint64_t x[32] = {0};
    size_t rate, full, remain, blocks;
    if (!out || (!msg && msg_bits) ||
        (bits != 512 && bits != 768 && bits != 1024))
        return -1;
    rate = 2048 - (unsigned)bits - 64;
    full = msg_bits / rate;
    remain = msg_bits % rate;
    blocks = full + (remain > rate - 2 ? 2 : 1);
    for (size_t b = 0; b < blocks; ++b) {
        uint64_t old[32];
        for (size_t bit = 0; bit < rate; ++bit) {
            size_t pos = b * rate + bit;
            unsigned value = 0;
            if (pos < msg_bits)
                value = (msg[pos / 8] >> (7 - pos % 8)) & 1;
            if (pos == msg_bits || (b == blocks - 1 && bit == rate - 1))
                value = 1;
            x[bit / 64] ^= (uint64_t)value << (bit % 64);
        }
        for (size_t i = rate / 64; i < 32; ++i)
            old[i] = x[i];
        iphe_oracle(x, iphe_constants, 5, 0);
        for (size_t i = rate / 64; i < 32; ++i)
            x[i] ^= old[i];
    }
    for (unsigned i = 0; i < (unsigned)bits / 8; ++i)
        out[i] = (unsigned char)(x[rate / 64 + i / 8] >> (8 * (i % 8)));
    return 0;
}
