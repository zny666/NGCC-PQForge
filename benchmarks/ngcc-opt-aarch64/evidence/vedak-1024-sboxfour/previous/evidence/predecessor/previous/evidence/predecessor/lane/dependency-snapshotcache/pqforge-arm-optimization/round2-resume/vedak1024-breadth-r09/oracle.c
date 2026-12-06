#include <assert.h>
#include <stdio.h>
#include <sys/mman.h>
#include <unistd.h>
#include "candidate/project/vendor/ngcc-opt-aarch64/hash-27/glue/Vedak-1024/CryptHash_AlgorithmInstance.c"

/* Independent Boolean minterms, not the vendor's byte lookup path. */
static unsigned nibble(unsigned x)
{
    const unsigned masks[4] = {0xae25, 0x3f48, 0xda1c, 0xb9b0};
    unsigned value = 0;
    for (unsigned b = 0; b < 4; ++b) {
        unsigned bit = 0;
        for (unsigned term = 0; term < 16; ++term) {
            unsigned equal = 1;
            for (unsigned k = 0; k < 4; ++k)
                equal &= 1 ^ (((x >> k) ^ (term >> k)) & 1);
            bit ^= equal & ((masks[b] >> term) & 1);
        }
        value |= bit << b;
    }
    return value;
}

static uint64_t substitute(uint64_t x)
{
    uint64_t result = 0;
    for (unsigned shift = 0; shift < 64; shift += 4)
        result |= (uint64_t)nibble((x >> shift) & 15) << shift;
    return result;
}

static uint32_t rotate(uint32_t x, unsigned n)
{
    uint32_t result = 0;
    for (unsigned b = 0; b < 32; ++b)
        result |= ((x >> ((b + n) % 32)) & 1u) << b;
    return result;
}

static void independent(uint64_t state[40])
{
    const unsigned rows[10] = {0x1c5,0x334,0x269,0xf2,0x38a,0x2a7,0x1b9,0x2dc,0x16e,0x353};
    const unsigned pi[10][4] = {{2,3,0,1},{1,0,3,2},{3,2,1,0},{3,2,1,0},
        {1,0,3,2},{0,1,2,3},{0,1,2,3},{2,3,0,1},{2,3,0,1},{0,1,2,3}};
    const unsigned alpha[10] = {15,0,0,15,15,0,10,10,5,5};
    const unsigned rho[10] = {4,1,3,0,7,0,5,3,5,1};
    for (unsigned round = 0; round < 40; ++round) {
        uint64_t s[40], linear[40];
        for (unsigned i = 0; i < 40; ++i) s[i] = substitute(state[i]);
        for (unsigned row = 0; row < 10; ++row)
            for (unsigned col = 0; col < 4; ++col) {
                linear[4*row+col] = 0;
                for (unsigned k = 0; k < 10; ++k)
                    if ((rows[row] >> k) & 1) linear[4*row+col] ^= s[4*k+col];
            }
        for (unsigned row = 0; row < 10; ++row)
            for (unsigned col = 0; col < 4; ++col) {
                uint64_t x = linear[4*row+pi[row][col]];
                uint32_t high = x >> 32, low = x;
                if ((alpha[row] >> col) & 1) {
                    uint32_t temporary = high; high = low; low = temporary;
                }
                state[4*row+col] = ((uint64_t)rotate(high,4*rho[row]) << 32) | rotate(low,4*rho[row]);
            }
        state[0] ^= (uint64_t)RC[round] << 32;
    }
}

static uint64_t random_word(void)
{
    static uint64_t x = 0x9174fabce02d3251ULL;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    return x;
}

/* Integer sponge oracle: bit packing and big-endian words are built independently. */
static void integer_digest(const unsigned char *msg, size_t bits, unsigned out,
                           unsigned char *digest)
{
    const size_t rate = 2560 - 2*out;
    size_t total = ((bits + 2 + rate - 1) / rate) * rate;
    uint64_t state[40] = {0};
    for (size_t base = 0; base < total; base += rate) {
        for (size_t bit = 0; bit < rate; ++bit) {
            size_t index = base + bit;
            unsigned value = index < bits ? (msg[index/8] >> (7-index%8)) & 1 :
                             (index == bits || index == total-1);
            state[bit/64] ^= (uint64_t)value << (63-bit%64);
        }
        independent(state);
    }
    for (size_t word = 0; word < out/64; ++word) {
        if (word && word % (rate/64) == 0) independent(state);
        uint64_t value = state[word % (rate/64)];
        for (unsigned byte = 0; byte < 8; ++byte)
            digest[word*8+byte] = (unsigned char)(value >> (56-8*byte));
    }
}

int main(void)
{
    for (unsigned b = 0; b < 256; ++b)
        assert(S_BOX_8[b] == ((nibble(b >> 4) << 4) | nibble(b & 15)));
    for (unsigned offset = 0; offset < 16; ++offset) {
        unsigned char guard[384], expected[320];
        for (unsigned test = 0; test < 256; ++test) {
            memset(guard, 0xa5, sizeof guard);
            unsigned char *p = guard + 32 + offset;
            for (unsigned i = 0; i < 320; ++i) {
                p[i] = (i + test) & 255;
                expected[i] = S_BOX_8[p[i]];
            }
            pqf_vedak1024_sbox((uint64_t *)(void *)p);
            assert(!memcmp(p, expected, 320));
            for (unsigned i = 0; i < sizeof guard; ++i)
                if (i < 32+offset || i >= 352+offset) assert(guard[i] == 0xa5);
        }
    }
    for (unsigned test = 0; test < 128; ++test) {
        uint64_t state[40], expected[40];
        for (unsigned i = 0; i < 40; ++i) state[i] = expected[i] = random_word();
        independent(expected);
        vedak_p40(state);
        assert(!memcmp(state, expected, sizeof state));
    }
    /* Assembly is not sanitizer-instrumented: inaccessible pages bound its accesses. */
    long page = sysconf(_SC_PAGESIZE);
    unsigned char *region = mmap(NULL, 3*page, PROT_NONE, MAP_PRIVATE|MAP_ANON, -1, 0);
    assert(region != MAP_FAILED && !mprotect(region+page, page, PROT_READ|PROT_WRITE));
    for (unsigned edge = 0; edge < 2; ++edge) {
        unsigned char *p = region + (edge ? 2*page-320 : page);
        memset(p, 0xff, 320);
        pqf_vedak1024_sbox((uint64_t *)(void *)p);
        for (unsigned i = 0; i < 320; ++i) assert(p[i] == S_BOX_8[255]);
    }
    assert(!munmap(region, 3*page));
    for (unsigned out = 512; out <= 1024; out += 256) {
        unsigned char msg[769], digest[256];
        memset(msg, 0x37, sizeof msg);
        for (unsigned bits = 0; bits <= 6144; ++bits) {
            memset(digest, 0xa5, sizeof digest);
            assert(!CryptHash(out, msg, bits, digest));
            for (unsigned i = out/8; i < sizeof digest; ++i) assert(digest[i] == 0xa5);
        }
    }
    unsigned oracle_cases = 0;
    unsigned char message[8193], expected[128], actual[128];
    for (unsigned i = 0; i < sizeof message; ++i) message[i] = (unsigned char)(i*37+113);
    const size_t lengths[] = {0,1,7,8,9,55,56,447,448,511,512,513,1022,1023,
        1024,1025,1534,1535,1536,1537,2047,2048,3071,3072,4095,4096,6144,65535,65536};
    for (unsigned out = 512; out <= 1024; out += 256)
        for (unsigned i = 0; i < sizeof lengths/sizeof lengths[0]; ++i) {
            integer_digest(message, lengths[i], out, expected);
            assert(!CryptHash(out, message, lengths[i], actual));
            assert(!memcmp(expected, actual, out/8));
            ++oracle_cases;
        }
    printf("PASS: 256 Boolean S-box checks; 4096 guarded offset cases; 128 independent p40 states; two page edges; 18435 candidate API bit-length cases; %u independent complete integer digest cases through 65536 bits.\n", oracle_cases);
    return 0;
}
