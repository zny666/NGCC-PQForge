#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

typedef struct { uint64_t A[20]; } State;
extern void ZuD1280_plain_Permute_Nrounds(State *, unsigned);
extern void ZuD1280_plain_Permute_6rounds(State *);
extern void ZuD1280_plain_Permute_12rounds(State *);
extern void ZuD1280_plain_AddBytes(State *, const uint8_t *, unsigned, unsigned);
extern void ZuD1280_plain_OverwriteBytes(State *, const uint8_t *, unsigned, unsigned);
extern void ZuD1280_plain_OverwriteWithZeroes(State *, unsigned);
extern void ZuD1280_plain_ExtractBytes(const State *, uint8_t *, unsigned, unsigned);
extern void ZuD1280_plain_ExtractAndAddBytes(const State *, const uint8_t *, uint8_t *, unsigned, unsigned);
extern int CryptHash(int, const unsigned char *, unsigned long long, unsigned char *);

static const uint64_t rc[12] = {0x58,0x38,0x3c0,0xd0,0x120,0x14,0x60,0x2c,0x380,0xf0,0x1a0,0x12};
static uint64_t rot(uint64_t a, unsigned n) { return (a << n) | (a >> (64-n)); }
static void rho(State *a)
{
    State b = *a;
    const unsigned shift[5] = {0,5,24,1,3}, col[5] = {0,3,1,0,2};
    for (unsigned y=1;y<5;y++)
        for (unsigned x=0;x<4;x++) a->A[y*4+x] = rot(b.A[y*4+(x+col[y])%4],shift[y]);
}
static void oracle(State *a, unsigned nr)
{
    if (nr>12) nr=12;
    for (unsigned r=12-nr;r<12;r++) {
        a->A[0] ^= rc[r];
        State b = *a;
        for (unsigned y=0;y<5;y++)
            for (unsigned x=0;x<4;x++)
                a->A[y*4+x] = b.A[y*4+x] ^ (~b.A[((y+1)%5)*4+x] & b.A[((y+2)%5)*4+x]);
        rho(a);
        uint64_t p[4]={0};
        for (unsigned i=0;i<20;i++) p[i%4] ^= a->A[i];
        for (unsigned i=0;i<20;i++) a->A[i] ^= rot(p[(i+3)%4],5) ^ rot(p[(i+3)%4],14);
        rho(a);
    }
}
static void guard(const uint8_t *a, unsigned size)
{
    for (unsigned i=0;i<size;i++) assert(a[i]==0xa5);
}
int main(void)
{
    unsigned cases=0;
    uint64_t prng=0x193e17cULL, checksum=0;
    struct { uint64_t left[4]; State s; uint64_t right[4]; } g;
    for (unsigned pattern=0;pattern<256;pattern++) {
        State initial;
        for (unsigned i=0;i<20;i++) {
            prng ^= prng<<13; prng ^= prng>>7; prng ^= prng<<17;
            initial.A[i]=pattern==0?0:pattern==1?UINT64_MAX:prng;
        }
        for (unsigned nr=0;nr<16;nr++) {
            memset(&g,0xa5,sizeof(g)); g.s=initial;
            State expected=initial; oracle(&expected,nr);
            ZuD1280_plain_Permute_Nrounds(&g.s,nr);
            assert(!memcmp(&g.s,&expected,160));
            guard((uint8_t *)g.left,32); guard((uint8_t *)g.right,32);
            if (nr==6 || nr==12) {
                g.s=initial;
                if (nr==6) ZuD1280_plain_Permute_6rounds(&g.s);
                else ZuD1280_plain_Permute_12rounds(&g.s);
                assert(!memcmp(&g.s,&expected,160));
            }
            checksum ^= g.s.A[0]; cases++;
        }
    }
    uint8_t input[320], copy[320], out[320], extracted[192];
    for (unsigned i=0;i<320;i++) input[i]=(uint8_t)(i*37+11);
    memcpy(copy,input,320);
    for (unsigned offset=0;offset<=160;offset++) {
        for (unsigned length=0;length<=160-offset;length++) {
            memset(&g,0xa5,sizeof(g));
            State expected=g.s;
            for (unsigned i=0;i<length;i++) ((uint8_t *)&expected)[offset+i] ^= input[i+1];
            ZuD1280_plain_AddBytes(&g.s,input+1,offset,length);
            assert(!memcmp(&g.s,&expected,160));
            memset(extracted,0xa5,sizeof(extracted));
            ZuD1280_plain_ExtractBytes(&g.s,extracted+16,offset,length);
            assert(!memcmp(extracted+16,((uint8_t *)&expected)+offset,length));
            guard(extracted,16); guard(extracted+16+length,192-16-length);
            memset(extracted,0xa5,sizeof(extracted));
            ZuD1280_plain_ExtractAndAddBytes(&g.s,input+1,extracted+16,offset,length);
            for (unsigned i=0;i<length;i++) assert(extracted[16+i]==(input[i+1]^((uint8_t *)&expected)[offset+i]));
            guard(extracted,16); guard(extracted+16+length,192-16-length);
            ZuD1280_plain_OverwriteBytes(&g.s,input+1,offset,length);
            memcpy(((uint8_t *)&expected)+offset,input+1,length);
            assert(!memcmp(&g.s,&expected,160));
            ZuD1280_plain_OverwriteWithZeroes(&g.s,length);
            memset(&expected,0,length);
            assert(!memcmp(&g.s,&expected,160));
            guard((uint8_t *)g.left,32); guard((uint8_t *)g.right,32);
            assert(!memcmp(input,copy,320)); cases++;
        }
    }
    const unsigned centers[]={0,192,384,576,448,896,1344,704,1408,2112};
    const int outputs[]={0,1,7,8,511,512,513,704,767,768,769,1023,1024,1025,2048};
    for (unsigned c=0;c<sizeof(centers)/sizeof(*centers);c++)
        for (int delta=-8;delta<=8;delta++) {
            int bits=(int)centers[c]+delta;
            if (bits<0) continue;
            for (unsigned k=0;k<sizeof(outputs)/sizeof(*outputs);k++) {
                memset(out,0xa5,sizeof(out));
                int requested=outputs[k], valid=requested==512||requested==768||requested==1024;
                int status=CryptHash(requested,input+1,(unsigned)bits,out+33);
                unsigned written=valid?(unsigned)requested/8:0;
                assert(status==(valid?0:1));
                guard(out,33); guard(out+33+written,320-33-written);
                assert(!memcmp(input,copy,320));
                for (unsigned i=0;i<written;i++) checksum=checksum*1099511628211ULL ^ out[33+i];
                cases++;
            }
        }
    printf("PASS %u checksum=%016llx\n",cases,(unsigned long long)checksum);
    return 0;
}
