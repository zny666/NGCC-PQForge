/* SPDX-License-Identifier: Apache-2.0
 * Little-endian field codecs for radix-52/radix-57 AArch64 parameters.
 * Keep the submitted reduction and invalid-input mask.
 */
void fp_encode(void *dst, const fp_t *a)
{
    spint c[Nlimbs];
    redc(*a,c);
    _Pragma("clang loop unroll(full)")
    for (unsigned k=0;k<Nbytes/8;k++) {
        unsigned bit=64*k, limb=bit/Radix, shift=bit%Radix;
        uint64_t word=c[limb]>>shift;
        if (limb+1<Nlimbs) word|=c[limb+1]<<(Radix-shift);
        memcpy((unsigned char *)dst+8*k,&word,8);
    }
}

uint32_t fp_decode(fp_t *d, const void *src)
{
    /* The submitted decoder writes its destination before consuming input.
     * Preserve that behavior when the two regions overlap. */
    if ((uintptr_t)d-(uintptr_t)src<Nbytes ||
        (uintptr_t)src-(uintptr_t)d<sizeof(fp_t))
        return pqf_reference_fp_decode(d,src);
    uint64_t words[Nbytes/8];
    memcpy(words,src,Nbytes);
    _Pragma("clang loop unroll(full)")
    for (unsigned j=0;j<Nlimbs;j++) {
        unsigned bit=Radix*j, k=bit/64, shift=bit%64;
        uint64_t value=words[k]>>shift;
        if (shift && k+1<Nbytes/8) value|=words[k+1]<<(64-shift);
        (*d)[j]=value&((UINT64_C(1)<<Radix)-1);
    }
    spint valid=(spint)-modfsb(*d);
    nres(*d,*d);
    for (unsigned j=0;j<Nlimbs;j++) (*d)[j]&=valid;
    return (uint32_t)valid;
}
