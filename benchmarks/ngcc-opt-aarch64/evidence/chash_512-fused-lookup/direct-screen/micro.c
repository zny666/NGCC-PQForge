
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <time.h>
#include <inttypes.h>
typedef void (*fn_t)(void *,const void *);
static uint64_t ns(clockid_t id){struct timespec t;clock_gettime(id,&t);return (uint64_t)t.tv_sec*1000000000+t.tv_nsec;}
int main(int argc,char **argv){
 if(argc!=4)return 2;
 void *a=dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),*b=dlopen(argv[2],RTLD_NOW|RTLD_LOCAL);
 fn_t f[2]={(fn_t)dlsym(a,"pqf_chash_permute"),(fn_t)dlsym(b,"pqf_chash_permute")};
 if(!f[0]||!f[1])return 3;
 uint8_t constants[448];FILE *file=fopen(argv[3],"rb");
 if(!file||fread(constants,1,448,file)!=448)return 4;fclose(file);
 puts("{\"records\":[");
 for(int batch=0;batch<90;batch++)for(int step=0;step<2;step++){
  int side=(batch+step)%2;uint8_t state[192];
  for(int i=0;i<192;i++)state[i]=(uint8_t)(i*37+batch);
  for(int i=0;i<64;i++)f[side](state,constants);
  uint64_t cpu=ns(CLOCK_PROCESS_CPUTIME_ID),wall=ns(CLOCK_MONOTONIC);
  for(int i=0;i<4096;i++)f[side](state,constants);
  uint64_t elapsed=ns(CLOCK_MONOTONIC)-wall,used=ns(CLOCK_PROCESS_CPUTIME_ID)-cpu,check=0;
  for(int i=0;i<192;i++)check=check*131+state[i];
  printf("%s{\"batch\":%d,\"side\":\"%s\",\"wall_ns\":%"PRIu64",\"cpu_ns\":%"PRIu64",\"checksum\":\"%016"PRIx64"\"}",
   batch||step?",\n":"",batch,side?"candidate":"current",elapsed,used,check);
 }
 puts("\n]}");return 0;
}
