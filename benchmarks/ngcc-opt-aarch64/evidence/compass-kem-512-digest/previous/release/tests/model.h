#ifndef COMPASS_INDEPENDENT_MODEL_H
#define COMPASS_INDEPENDENT_MODEL_H
#include <stdint.h>
#include <stddef.h>
#include <string.h>

/* Use division/floor explicitly; never rely on signed C overflow or shifts. */
static int64_t floor_div(int64_t a, int64_t d)
{
    int64_t v = a / d;
    return v - (a % d < 0);
}
static int16_t narrow16(int64_t a)
{
    uint16_t u = (uint16_t)(uint64_t)a;
    return (int16_t)(u < 32768 ? (int32_t)u : (int32_t)u - 65536);
}
static int16_t model_mont(int16_t a, int16_t b, int q, int qi)
{
    int64_t p = (int64_t)a * b;
    int16_t m = narrow16(p * qi);
    return narrow16(floor_div(p - (int64_t)m * q, 65536));
}
static int16_t model_barrett(int64_t a, int q)
{
    int16_t s = narrow16(a);
    int v = ((1 << 26) + q / 2) / q;
    int64_t t = floor_div((int64_t)s * v + (1 << 25), 1 << 26);
    /* Reference t*=q is itself int16, followed by int16 return. */
    return narrow16((int64_t)s - narrow16(t * q));
}
static void model_ntt(int16_t *r, const int16_t *z, unsigned n, int q,
                      int qi, int inverse)
{
    unsigned k = inverse ? n / 2 - 1 : 1;
    for (unsigned len = inverse ? 2 : n / 2;
         inverse ? len <= n / 2 : len >= 2;
         len = inverse ? len * 2 : len / 2) {
        for (unsigned start = 0; start < n; start += len * 2) {
            int16_t t = z[k];
            k = inverse ? k - 1 : k + 1;
            for (unsigned j = start; j < start + len; ++j) {
                int16_t a = r[j], b = r[j + len];
                if (inverse) {
                    r[j] = model_barrett((int64_t)a + b, q);
                    int16_t d = narrow16((int64_t)b - a);
                    if (q == 7681)
                        d = model_barrett(d, q);
                    r[j + len] = model_mont(d, t, q, qi);
                } else {
                    int16_t p = model_mont(b, t, q, qi);
                    r[j] = narrow16((int64_t)a + p);
                    r[j + len] = narrow16((int64_t)a - p);
                    if (q == 7681) {
                        r[j] = model_barrett(r[j], q);
                        r[j + len] = model_barrett(r[j + len], q);
                    }
                }
            }
        }
    }
    if (inverse)
        for (unsigned i = 0; i < n; ++i)
            r[i] = model_mont(r[i], q == 3329 ? 1441 : 1912, q, qi);
}
static void model_base(int16_t *r, const int16_t *a, const int16_t *b,
                       const int16_t *z, unsigned n, int q, int qi)
{
    for (unsigned j = 0; j < n; j += 2) {
        int16_t t = (j & 2) ? narrow16(-(int64_t)z[j / 4]) : z[j / 4];
        int16_t p = model_mont(model_mont(a[j+1], b[j+1], q, qi), t, q, qi);
        r[j] = narrow16((int64_t)p + model_mont(a[j], b[j], q, qi));
        r[j+1] = narrow16((int64_t)model_mont(a[j], b[j+1], q, qi)
                         + model_mont(a[j+1], b[j], q, qi));
    }
}

/* Independently written scalar SM3, unsigned wrap and zero-safe rotation.
 * The protocol uses byte messages; bit-tail tests are covered separately.
 */
static uint32_t rol32(uint32_t v, unsigned n)
{
    n &= 31;
    return (v << n) | (v >> ((32 - n) & 31));
}
static uint32_t be32(const uint8_t *p)
{
    return (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 |
           (uint32_t)p[2] << 8 | p[3];
}
static void putbe32(uint8_t *p, uint32_t v)
{
    p[0] = v >> 24; p[1] = v >> 16; p[2] = v >> 8; p[3] = v;
}
static void model_sm3_compress(uint32_t s[8], const uint8_t *p)
{
    uint32_t w[68];
    for (unsigned i = 0; i < 16; ++i)
        w[i] = be32(p + 4*i);
    for (unsigned i = 16; i < 68; ++i) {
        uint32_t t = w[i-16] ^ w[i-9] ^ rol32(w[i-3], 15);
        w[i] = t ^ rol32(t, 15) ^ rol32(t, 23) ^ rol32(w[i-13], 7) ^ w[i-6];
    }
    uint32_t a=s[0], b=s[1], c=s[2], d=s[3], e=s[4], f=s[5], g=s[6], h=s[7];
    for (unsigned i = 0; i < 64; ++i) {
        uint32_t aa = rol32(a,12);
        uint32_t ss1 = rol32(aa + e + rol32(i<16 ? 0x79cc4519U : 0x7a879d8aU, i),7);
        uint32_t ff = i<16 ? a^b^c : (a&b)|(a&c)|(b&c);
        uint32_t gg = i<16 ? e^f^g : (e&f)|(~e&g);
        uint32_t t1 = ff + d + (ss1^aa) + (w[i]^w[i+4]);
        uint32_t t2 = gg + h + ss1 + w[i];
        d=c; c=rol32(b,9); b=a; a=t1;
        h=g; g=rol32(f,19); f=e; e=t2^rol32(t2,9)^rol32(t2,17);
    }
    s[0]^=a; s[1]^=b; s[2]^=c; s[3]^=d;
    s[4]^=e; s[5]^=f; s[6]^=g; s[7]^=h;
}
static void model_sm3_bits(const uint8_t *p, size_t bits, uint8_t out[32])
{
    uint32_t s[8] = {0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
                     0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e};
    size_t blocks=bits/512, rem=bits%512;
    for (size_t i=0; i<blocks; ++i)
        model_sm3_compress(s, p+64*i);
    uint8_t tail[128] = {0};
    memcpy(tail, p+64*blocks, (rem+7)/8);
    tail[rem/8] &= (uint8_t)(0xffU << (8-rem%8));
    tail[rem/8] |= (uint8_t)(0x80U >> (rem%8));
    size_t last = rem < 448 ? 64 : 128;
    uint64_t length=bits;
    for (unsigned i=0; i<8; ++i)
        tail[last-1-i]=(uint8_t)(length>>(8*i));
    model_sm3_compress(s,tail);
    if (last==128)
        model_sm3_compress(s,tail+64);
    for (unsigned i=0; i<8; ++i)
        putbe32(out+4*i,s[i]);
}
static void model_sm3(const uint8_t *p, size_t bytes, uint8_t out[32])
{
    model_sm3_bits(p,bytes*8,out);
}
static void model_xof(uint8_t *out, size_t outbits, const uint8_t *msg,
                      size_t bits)
{
    uint8_t input[1032], digest[32];
    memset(out,0,(outbits+7)/8);
    for (size_t base=0; base<outbits; base+=256) {
        memset(input,0,sizeof(input));
        for (size_t b=0;b<bits;++b)
            input[b/8]|=((msg[b/8]>>(7-b%8))&1U)<<(7-b%8);
        uint32_t counter=(uint32_t)(base/256+1);
        for (unsigned b=0;b<32;++b)
            input[(bits+b)/8]|=((counter>>(31-b))&1U)<<(7-(bits+b)%8);
        model_sm3_bits(input,bits+32,digest);
        size_t take=outbits-base<256?outbits-base:256;
        for (size_t b=0;b<take;++b)
            out[(base+b)/8]|=((digest[b/8]>>(7-b%8))&1U)<<(7-(base+b)%8);
    }
}
static void model_hashg(uint8_t out[64], const uint8_t *msg, size_t n)
{
    static const uint8_t key[64]={
        0x53,0x07,0xf6,0xd5,0xeb,0x6a,0x3c,0xed,0x3d,0x24,0xc5,0x3c,0xc9,0xc8,0x2c,0xce,
        0x2f,0x89,0x36,0x39,0x70,0x23,0xf0,0x69,0x5c,0x26,0xc8,0x0c,0x1a,0xb1,0x82,0xa7,
        0x1d,0xb0,0x2b,0xa9,0x2f,0x54,0x40,0x18,0x11,0x5a,0x96,0xe7,0x19,0x66,0x2c,0xa3,
        0x2b,0x7c,0x7e,0xfc,0x0a,0x6d,0x24,0x82,0x15,0x07,0x66,0xba,0x6f,0x65,0x5b,0x8e};
    uint8_t inner[1090], outer[96], h[32], k1[32], concat[64];
    for (unsigned i=0;i<64;++i) {
        inner[i]=key[i]^0x36; outer[i]=key[i]^0x5c;
    }
    inner[64]=2; inner[65]=0; memcpy(inner+66,msg,n);
    model_sm3(inner,66+n,h);
    memcpy(outer+64,h,32); model_sm3(outer,96,k1);
    memcpy(inner,msg,n); inner[n]=2; inner[n+1]=0;
    model_sm3(inner,n+2,out);
    memcpy(concat,k1,32); memcpy(concat+32,out,32);
    model_sm3(concat,64,out+32);
}
typedef struct { uint8_t v[55], c[55], count[55]; } model_rng;
static void big_inc(uint8_t *p)
{
    for (unsigned i=55; i!=0; --i)
        if (++p[i-1])
            break;
}
static void model_df(uint8_t out[55], const uint8_t *p, size_t n)
{
    uint8_t input[1029], temp[64];
    input[0]=1;
    putbe32(input+1,440);
    memcpy(input+5,p,n);
    model_sm3(input,n+5,temp);
    input[0]=2;
    model_sm3(input,n+5,temp+32);
    memcpy(out,temp,55);
}
static void model_seed(model_rng *s, const uint8_t *p, size_t n)
{
    uint8_t input[56];
    memset(s,0,sizeof(*s));
    model_df(s->v,p,n);
    input[0]=0;
    memcpy(input+1,s->v,55);
    model_df(s->c,input,56);
    big_inc(s->count);
}
static void model_random(model_rng *s, uint8_t *out, size_t bits)
{
    size_t bytes=(bits+7)/8;
    uint8_t data[55], w[32], input[56], h[55]={0};
    memcpy(data,s->v,55);
    for (size_t at=0; at<bytes; at+=32) {
        model_sm3(data,55,w);
        size_t take=bytes-at < 32 ? bytes-at : 32;
        memcpy(out+at,w,take);
        big_inc(data);
    }
    if (bits%8)
        out[bytes-1] &= (uint8_t)(0xffU << (8-bits%8));
    input[0]=3;
    memcpy(input+1,s->v,55);
    model_sm3(input,56,h+23);
    unsigned carry=0;
    for (unsigned i=55; i!=0; --i) {
        unsigned t=s->v[i-1]+h[i-1]+s->c[i-1]+s->count[i-1]+carry;
        s->v[i-1]=(uint8_t)t;
        carry=t>>8;
    }
    big_inc(s->count);
}
/* Eager 8192-byte oracle, independent SM3, exact reference chunk restarts. */
static unsigned model_reject(int16_t *out, unsigned count, const uint8_t *p,
                             unsigned bytes, int q)
{
    unsigned at=0, have=0;
    if (q==3329) {
        while (have<count && at+3<=bytes) {
            unsigned a=(p[at]|(unsigned)p[at+1]<<8)&4095;
            unsigned b=(p[at+1]>>4|(unsigned)p[at+2]<<4)&4095;
            at+=3;
            if (a<3329) out[have++]=(int16_t)a;
            if (have<count && b<3329) out[have++]=(int16_t)b;
        }
    } else {
        /* Independent bit-index extraction; discards tail at each call. */
        for (unsigned bit=0; have<count && bit+13<=bytes*8; bit+=13) {
            unsigned v=0;
            for (unsigned j=0; j<13; ++j)
                v|=((p[(bit+j)/8]>>((bit+j)%8))&1U)<<j;
            if (v<7681) out[have++]=(int16_t)v;
        }
    }
    return have;
}
static int model_matrix(int16_t *out, const uint8_t seed[32], unsigned n,
                        unsigned k, int q, int transpose)
{
    uint8_t input[38], eager[8192];
    for (unsigned i=0; i<k; ++i) for (unsigned j=0; j<k; ++j) {
        memcpy(input,seed,32);
        input[32]=transpose?i:j;
        input[33]=transpose?j:i;
        for (unsigned c=1; c<=256; ++c) {
            putbe32(input+34,c);
            model_sm3(input,38,eager+(c-1)*32);
        }
        unsigned bytes=q==3329?504:1008;
        int16_t *p=out+(i*k+j)*n;
        unsigned got=model_reject(p,n,eager,bytes,q), at=bytes;
        while (got<n) {
            if (at+168>8192)
                return -1; /* Reference would go out of bounds: do not bless it. */
            got+=model_reject(p+got,n-got,eager+at,168,q);
            at+=168;
        }
    }
    return 0;
}
#endif
