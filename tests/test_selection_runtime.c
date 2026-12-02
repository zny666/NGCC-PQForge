#include <pqforge/crypto.h>
#include <stdlib.h>
#include <string.h>

#define CHECK(condition) do { if (!(condition)) return 1; } while (0)

int main(int argc, char **argv)
{
    CHECK(argc == 2);
    CHECK(pqf_impl_count() == strtoul(argv[1], NULL, 10));
    PQF_LIBCTX *lib = pqf_libctx_new(NULL);
    CHECK(lib);
    PQF_KEM *kem = NULL;
    CHECK(pqf_kem_fetch(lib, "not-selected", "auto", &kem) == PQF_ERR_ALGORITHM);
    CHECK(!kem);
    for (size_t i = 0; i < pqf_impl_count(); ++i) {
        PQF_IMPL_INFO info;
        CHECK(pqf_impl_info(i, &info) == PQF_OK);
        int status = pqf_kem_fetch(lib, info.name, info.backend, &kem);
        CHECK(status == (info.available ? PQF_OK : PQF_ERR_UNAVAILABLE));
        if (kem) {
            PQF_IMPL_INFO actual;
            CHECK(pqf_kem_info(kem, &actual) == PQF_OK);
            CHECK(!strcmp(actual.name, info.name) && !strcmp(actual.backend, info.backend));
            pqf_kem_free(kem);
            kem = NULL;
        }
    }
    pqf_libctx_free(lib);
    return 0;
}
