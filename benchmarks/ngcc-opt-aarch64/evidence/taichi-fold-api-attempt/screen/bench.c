
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static double ns(clockid_t c){struct timespec t;clock_gettime(c,&t);return t.tv_sec*1e9+t.tv_nsec;}
int main(int argc,char **argv){
 void *libs[2];void (*f[2])(void*,int);uint64_t states[2][30];
 for(int k=0;k<2;k++){libs[k]=dlopen(argv[k+1],RTLD_NOW);if(!libs[k])return 2;
 f[k]=dlsym(libs[k],"pqf_taichi_permute");if(!f[k])return 3;
 for(int j=0;j<30;j++)states[k][j]=j*1234567ULL+3;}
 int rounds=atoi(argv[3]),reps=10000;
 for(int k=0;k<2;k++)for(int j=0;j<1000;j++)f[k](states[k],rounds);
 for(int b=0;b<3;b++)for(int s=0;s<30;s++)for(int p=0;p<2;p++){
 int k=(b+s+p)%2;double w=ns(CLOCK_MONOTONIC),c=ns(CLOCK_PROCESS_CPUTIME_ID);
 for(int j=0;j<reps;j++)f[k](states[k],rounds);
 c=ns(CLOCK_PROCESS_CPUTIME_ID)-c;w=ns(CLOCK_MONOTONIC)-w;
 printf("{\"batch\":%d,\"sample\":%d,\"side\":%d,\"wall\":%.6f,\"cpu\":%.6f,\"sink\":%llu}\n",
 b,s,k,w/reps,c/reps,(unsigned long long)states[k][0]);
 }return 0;
}
