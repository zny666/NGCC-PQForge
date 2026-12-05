PQF_REMOVE_yuanyang-512 := src/yuanyang-512/ntt.c
PQF_ADD_yuanyang-512 := <repo>/vendor/ngcc-opt-aarch64/kem-40/asm/forward.S <repo>/vendor/ngcc-opt-aarch64/kem-40/glue/ntt.c
PQF_INC_yuanyang-512 := 
PQF_DEFS_yuanyang-512 := 
include Makefile
