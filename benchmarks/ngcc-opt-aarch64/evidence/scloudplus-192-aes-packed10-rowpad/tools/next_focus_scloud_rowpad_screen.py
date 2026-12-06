"""Prove bounded initialization for the actual Scloud A-row decoder."""
import re
from next_pair import C,R,H,run,sha,save
from next_focus_polarlac_pointwise_screen import function
L=C/"focus-scloud-rowpad-r227"

def candidate():
    text=(R/"vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c").read_text()
    old="    uint8_t packed[8 * PACKSTRIDE + 16] = {0};"
    assert text.count(old)==1
    new="""    uint8_t packed[8 * PACKSTRIDE + 16];
    /* Each x16 decoder reads 20 useful bytes plus six lookup-window bytes.
     * Generators fill every useful byte, including their fallback paths.
     * Initialize only the six-byte row tails before generating the rows;
     * a tail may cross a stride boundary and is then overwritten by that row.
     */
    _Static_assert(PACKSTRIDE >= scloudplus_a_bytes_per_row,
                   "A-row byte stride");
    for (size_t r = 0; r < 8; ++r)
        memset(packed + r * PACKSTRIDE + scloudplus_a_bytes_per_row, 0, 6);"""
    return text.replace(old,new)

TEST=r'''
#include <assert.h>
#include <stdio.h>
static uint8_t *base;
static unsigned char initialized[8*PACKSTRIDE+16];
static uint8_t byte_at(size_t r,size_t j){return (uint8_t)(r*73+j*29+17);}
static void rows_write(uint8_t *p,size_t n,size_t row){
    for(size_t j=0;j<n;j++){p[j]=byte_at(row,j);initialized[p-base+j]=1;}
}
static void aes_mock(uint32_t counter,size_t blocks,const uint8_t *seed,uint8_t *p){
    (void)seed;assert(blocks==8*scloudplus_a_blocks_per_row);
    size_t row=counter/scloudplus_a_blocks_per_row;
    for(size_t r=0;r<8;r++)rows_write(p+r*PACKSTRIDE,PACKSTRIDE,row+r);
}
static void shake2_mock(uint8_t *a,uint8_t *b,size_t n,
                        const uint8_t *sa,const uint8_t *sb,size_t m){
    uint32_t ra=0,rb=0;assert(m==scloudplus_seedA_bytes+4);
    for(size_t j=0;j<4;j++){ra|=(uint32_t)sa[scloudplus_seedA_bytes+j]<<(8*j);rb|=(uint32_t)sb[scloudplus_seedA_bytes+j]<<(8*j);}
    rows_write(a,n,ra);rows_write(b,n,rb);
}
static void shake8_mock(uint8_t *p,size_t stride,size_t n,const uint8_t *seed,uint32_t row){
    (void)seed;assert(stride==PACKSTRIDE);
    for(size_t r=0;r<8;r++)rows_write(p+r*stride,force_fallback?n:stride,row+r);
}
static int sm3_mock(uint8_t *out[8],size_t n,const uint8_t *seed,uint32_t row){
    (void)seed;for(size_t r=0;r<8;r++)rows_write(out[r],n,row+r);return 0;
}
static void check_unpack(const uint8_t *in,uint16_t *out){
    for(size_t j=0;j<26;j++)assert(initialized[in-base+j]);
    unpack10_x16(in,out);
}
#define AES128_CTR_zero_sch aes_mock
#define pqf_scloud_shake128x2 shake2_mock
#define pqf_scloud_shake128x8 shake8_mock
#define sm3_bounded_xof8_a_rows sm3_mock
'''

def main():
    L.mkdir();src=R/"vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c"
    changed=candidate();(L/"matrix_asm.c").write_text(changed)
    header=(R/"vendor/ngcc-opt-aarch64/kem-35/neon/matrix_neon_internal.h").read_text()
    unpack=[]
    for n in ("unpack10_x8_u16","unpack10_x16"):
        a,b,_=function(header,n);unpack.append(header[a:b])
    a,b,_=function(changed,"a_rows8");actual=changed[a:b]
    actual=actual.replace("    uint8_t packed[8 * PACKSTRIDE + 16];",
        "    uint8_t packed[8 * PACKSTRIDE + 16];\n"
        "    memset(packed,poison,sizeof(packed));base=packed;memset(initialized,0,sizeof(initialized));")
    actual=actual.replace("    for (size_t r = 0; r < 8; ++r)\n        memset(packed + r * PACKSTRIDE + scloudplus_a_bytes_per_row, 0, 6);",
        "    for(size_t r=0;r<8;r++) {memset(packed+r*PACKSTRIDE+scloudplus_a_bytes_per_row,0,6);"
        "memset(initialized+r*PACKSTRIDE+scloudplus_a_bytes_per_row,1,6);}")
    actual=actual.replace("unpack10_x16(","check_unpack(")
    summaries={}
    for level in (128,192,256,384,512):
        p=R/(f"vendor/ngcc/kem-35/Implementations and Test_Vectors/Implementations/Reference_Implementation/Scloudplus-{level}/kem/parameters.h")
        text=p.read_text()
        dims={n:int(re.search(r"#define "+n+r" (\d+)",text)[1])
              for n in ("scloudplus_n","scloudplus_a_bytes_per_row","scloudplus_a_blocks_per_row","scloudplus_a_padded_bytes_per_row","scloudplus_seedA_bytes")}
        for mode in ("AES","SHAKE","SHAKE_SME","SM3"):
            d=L/(str(level)+"-"+mode);d.mkdir()
            prefix="#include <stdint.h>\n#include <stddef.h>\n#include <string.h>\n#include <arm_neon.h>\n"
            prefix+="".join(f"#define {k} {v}\n" for k,v in dims.items())
            prefix+="#define SHAKE128_RATE 168\n#define SCLOUDPLUS_FAMILY_"+mode.split("_")[0]+" 1\n"
            prefix+="#define PACKSTRIDE "+("(((scloudplus_a_bytes_per_row+167)/168)*168)\n#define SCLOUDPLUS_SHAKE_ASM_SME 1\n" if mode.endswith("SME") else "scloudplus_a_padded_bytes_per_row\n")
            prefix+="typedef struct {uint8_t seed[scloudplus_seedA_bytes],schedule[176];} a_state;\nstatic int force_fallback,poison;\n"
            main=r'''
int main(void){
    a_state st={{0},{0}};uint16_t out[8*scloudplus_n];size_t checks=0;
    for(size_t row=0;row<64;row++)for(force_fallback=0;force_fallback<2;force_fallback++)
        for(poison=0;poison<256;poison+=51){
            a_rows8(&st,row*8,out);
            for(size_t r=0;r<8;r++)for(size_t j=0;j<scloudplus_n;j++){
                size_t bit=10*j,pos=bit/8,shift=bit%8;
                uint32_t w=(uint32_t)byte_at(row*8+r,pos)|((uint32_t)byte_at(row*8+r,pos+1)<<8);
                assert(out[r*scloudplus_n+j]==((w>>shift)&1023));
            }
            checks++;
        }
    printf("PASS %zu initialized-read and independent decode cases\n",checks);
}
'''
            (d/"test.c").write_text(prefix+"\n".join(unpack)+TEST+actual+main)
            for tag,flags in (("native",[]),("sanitized",["-fsanitize=address,undefined","-fno-sanitize-recover=all"])):
                run(d,"compile-"+tag,["clang","-O3","-UNDEBUG",*flags,d/"test.c","-o",d/tag])
                run(d,"test-"+tag,[d/tag])
                assert "PASS 768 " in (d/("test-"+tag+".log")).read_text()
            summaries[d.name]=dict(status="PASS",cases=768,dimensions=dims,
                cryptographic_generation_mocked=True,decoder_actual_source=True,
                initialized_read_mask=True,poison_values=6,full_and_fallback_writes=True,
                sanitizers=True)
    save(L/"screen.json",dict(status="PASS",profiles=summaries,
        current_sha256=sha(src),source_sha256=sha(L/"matrix_asm.c"),helper_sha256=sha(__file__),
        full_kem_verified=False,native_limit=4))
    print("SCLOUD ROWPAD INITIALIZED READ SCREEN PASS",len(summaries),flush=True)

if __name__=="__main__":main()
