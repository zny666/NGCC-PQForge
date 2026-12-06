#include <pqforge/crypto.h>

/* Exact error-string helper from src/core/crypto.c; no algorithm bodies. */
const char *pqf_error_string(int e)
{
    switch (e) {
    case PQF_OK: return "success";
    case PQF_ERR_ARGUMENT: return "invalid argument";
    case PQF_ERR_MEMORY: return "allocation failed";
    case PQF_ERR_UNAVAILABLE: return "requested implementation unavailable";
    case PQF_ERR_BUFFER: return "buffer capacity or input length mismatch";
    case PQF_ERR_RANDOM: return "random source failed";
    case PQF_ERR_KEY: return "invalid key or private key required";
    case PQF_ERR_ALGORITHM: return "algorithm identity mismatch";
    case PQF_ERR_INTERNAL: return "algorithm operation failed";
    default: return "unknown error";
    }
}
