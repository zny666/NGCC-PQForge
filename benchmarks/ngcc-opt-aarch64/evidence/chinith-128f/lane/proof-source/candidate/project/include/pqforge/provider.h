#ifndef PQFORGE_PROVIDER_H
#define PQFORGE_PROVIDER_H
/* Custom OpenSSL OSSL_PARAM names. Backend selection never alters key identity. */
#define PQF_PARAM_BACKEND "pqforge-backend"
#define PQF_PARAM_ACTUAL_BACKEND "pqforge-actual-backend"
#define PQF_PARAM_ALGORITHM "pqforge-algorithm"
#define PQF_PARAM_SOURCE_COMMIT "pqforge-source-commit"
#define PQF_PARAM_CIPHERTEXT_BYTES "pqforge-ciphertext-bytes"
#define PQF_PARAM_SECRET_BYTES "pqforge-shared-secret-bytes"
#endif
