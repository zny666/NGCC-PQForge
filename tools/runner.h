#ifndef PQFORGE_RUNNER_H
#define PQFORGE_RUNNER_H
#include <pqforge/crypto.h>
double pqf_now_ns(void);
void pqf_print_measurements(const PQF_IMPL_INFO *, const char *, unsigned, const char *,
                             const char *, const char *, const double *);
int pqf_evp_run(const char *, const char *, unsigned, const char *, const char *, int);
#endif
