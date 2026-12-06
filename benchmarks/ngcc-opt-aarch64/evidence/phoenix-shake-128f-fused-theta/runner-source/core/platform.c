#include "internal.h"
#include <openssl/rand.h>
#include <limits.h>
#include <string.h>
#if defined(__APPLE__) && defined(__aarch64__)
#include <sys/sysctl.h>
#elif defined(__linux__) && defined(__aarch64__)
#include <sys/auxv.h>
#include <asm/hwcap.h>
#elif defined(__x86_64__)
#include <cpuid.h>
#endif

void pqf_cleanse(void *data, size_t len)
{
    volatile uint8_t *p = data;
    while (len--) *p++ = 0;
}

int pqf_system_random(void *user, uint8_t *out, size_t len)
{
    (void)user;
    while (len) {
        int chunk = len > INT_MAX ? INT_MAX : (int)len;
        if (RAND_bytes(out, chunk) != 1) return -1;
        out += chunk;
        len -= (size_t)chunk;
    }
    return 0;
}

int pqf_backend_available(const char *backend)
{
    if (!strcmp(backend, "scalar")) return 1;
#if defined(__APPLE__) && defined(__aarch64__)
    if (!strcmp(backend, "neon")) {
        int aes = 0; size_t len = sizeof(aes);
        return sysctlbyname("hw.optional.arm.FEAT_AES", &aes, &len, NULL, 0) == 0 && aes;
    }
#elif defined(__linux__) && defined(__aarch64__)
    if (!strcmp(backend, "neon"))
        return (getauxval(AT_HWCAP) & (HWCAP_ASIMD | HWCAP_AES)) == (HWCAP_ASIMD | HWCAP_AES);
#elif defined(__x86_64__)
    if (!strcmp(backend, "avx2")) {
        unsigned a, b, c, d, low, high;
        if (!__get_cpuid(1, &a, &b, &c, &d)) return 0;
        if ((c & (bit_OSXSAVE | bit_AVX | bit_AES | bit_POPCNT)) !=
            (bit_OSXSAVE | bit_AVX | bit_AES | bit_POPCNT)) return 0;
        __asm__ volatile("xgetbv" : "=a"(low), "=d"(high) : "c"(0));
        (void)high;
        if ((low & 6u) != 6u) return 0;
        if (!__get_cpuid_count(7, 0, &a, &b, &c, &d)) return 0;
        return (b & (bit_AVX2 | bit_BMI2)) == (bit_AVX2 | bit_BMI2);
    }
#endif
    return 0;
}
