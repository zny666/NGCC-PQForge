
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static double ns(clockid_t c) {struct timespec t;clock_gettime(c,&t);return t.tv_sec*1e9+t.tv_nsec;}
int main(int argc,char **argv) {
 void *lib=dlopen(argv[1],RTLD_NOW);if(!lib)return 2;
 void (*fn)(void*,void*,unsigned)=dlsym(lib,argv[2]);if(!fn)return 3;
 uint64_t s[30],rc[40];for(int i=0;i<30;i++)s[i]=i*1234567ULL+3;
 for(int i=0;i<40;i++)rc[i]=i*56789ULL+7;
 unsigned rounds=atoi(argv[3]);int reps=20000;
 for(int i=0;i<1000;i++)fn(s,rc,rounds);
 double w=ns(CLOCK_MONOTONIC),c=ns(CLOCK_PROCESS_CPUTIME_ID);
 for(int i=0;i<reps;i++)fn(s,rc,rounds);
 c=ns(CLOCK_PROCESS_CPUTIME_ID)-c;w=ns(CLOCK_MONOTONIC)-w;
 printf("{\"wall\":%.6f,\"cpu\":%.6f,\"sink\":%llu}\n",w/reps,c/reps,(unsigned long long)s[0]);
 return 0;
}
