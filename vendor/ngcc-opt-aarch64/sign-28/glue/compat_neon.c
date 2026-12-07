/* SPDX-License-Identifier: MIT
 * Volatile assembly stores retain explicit clearing even for dead buffers.
 */
#define sydo_explicit_bzero sydo_explicit_bzero_predecessor
#include "../../../ngcc/sign-28/Implementations/Reference_Implementation/sydo_160f/src/compat.c"
#undef sydo_explicit_bzero
void sydo_explicit_bzero(void *buffer, size_t n) {
  unsigned char *p=buffer;
  for (;n>=64;n-=64,p+=64)
    __asm__ volatile("stp xzr,xzr,[%0]\n"
                     "stp xzr,xzr,[%0,#16]\n"
                     "stp xzr,xzr,[%0,#32]\n"
                     "stp xzr,xzr,[%0,#48]" : : "r"(p) : "memory");
  for (;n>=16;n-=16,p+=16)
    __asm__ volatile("stp xzr,xzr,[%0]" : : "r"(p) : "memory");
  volatile unsigned char *tail=p;
  for (;n;--n,++tail) *tail=0;
}
