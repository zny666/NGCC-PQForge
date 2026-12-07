/* XRH complete-hash paired measurement: ninety batches per implementation.
 * Reuse the public NGCC API and the normal runner's output checks.
 * SPDX-License-Identifier: Apache-2.0
 */
#define main pqf_ngcc_runner_main
#include "ngcc_runner.c"
#undef main
#ifdef __APPLE__
#include <pthread/qos.h>
#endif

int main(int argc, char **argv)
{
    if (argc != 6) {
        fprintf(stderr,"usage: %s reference.so optimized.so reference.json optimized.json phase\n",argv[0]);
        return 2;
    }
#ifdef __APPLE__
    if (pthread_set_qos_class_self_np(QOS_CLASS_USER_INITIATED,0)) return 2;
#endif
    cpu_timing=1;
    hash_repetitions=262144;
    unsigned phase=strtoul(argv[5],NULL,10);
    if (phase>1) return 2;
    PQF_NGCC *ctx[2]={0};
    PQF_NGCC_INFO info[2];
    measurements rows[2][90]={0};
    int status=0;
    for (unsigned s=0;s<2;s++) {
        status=pqf_ngcc_open(argv[1+s],NULL,&ctx[s]);
        if (status) goto done;
        pqf_ngcc_info(ctx[s],&info[s]);
    }
    if (strcmp(info[0].id,info[1].id) || strcmp(info[0].instance,info[1].instance)
        || info[0].type!=PQF_NGCC_HASH || info[1].type!=PQF_NGCC_HASH) {
        status=2; goto done;
    }
    for (unsigned sample=0;sample<90;sample++) {
        unsigned char seed[48];
        for (unsigned k=0;k<48;k++)
            seed[k]=(unsigned char)(k+((uint64_t)sample>>((k%8)*8)));
        for (unsigned j=0;j<2;j++) {
            unsigned s=(sample+j+phase)&1;
            status=pqf_ngcc_seed(ctx[s],seed,sizeof seed);
            if (!status) status=selftest(ctx[s],&info[s],&rows[s][sample],56);
            if (status) goto done;
        }
        if (rows[0][sample].case_checksum!=rows[1][sample].case_checksum) {
            status=3; goto done;
        }
    }
    for (unsigned s=0;s<2;s++)
        if (save_measurements(argv[3+s],&info[s],rows[s],90,56,1,0)) {
            status=4; goto done;
        }
done:
    for (unsigned s=0;s<2;s++) if (ctx[s]) pqf_ngcc_close(ctx[s]);
    return status!=0;
}
