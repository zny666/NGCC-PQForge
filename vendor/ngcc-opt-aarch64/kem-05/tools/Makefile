# Deferred parent-only runtime gate. Never invoked during STRICT STATIC.
# Output and all transcripts stay inside this candidate's cache.
.NOTPARALLEL:
ROOT := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/../../../..)
BASE := $(ROOT)/vendor/ngcc-opt-aarch64/kem-05
REF := $(ROOT)/vendor/ngcc/kem-05/Implementations/reference
CACHE := /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/kem-05
LEVEL ?= 128
OUT := $(CACHE)/runtime/$(LEVEL)
CC := clang
OPENSSL ?= /opt/homebrew/opt/openssl@3
CPPFLAGS := -I$(REF) -I$(REF)/kat -I$(OPENSSL)/include \
            -DNIST_RAND=1 -DBIKE_SECURITY_$(LEVEL) -DBIKE_MLTHRE_ENABLED=1
CFLAGS := -O2 -std=gnu11 -fwrapv -fno-strict-aliasing -fPIC \
          -march=armv8.4-a+crypto+sha3
LDLIBS := -L$(OPENSSL)/lib -lcrypto -lm
COMMON_NAMES := conversions.c decode_ml.c hash_wrapper.c kem.c mlthre_model.c \
                mlthre_policy.c mlthre_runtime_sampling.c ring_buffer.c sampling.c \
                threshold.c utilities.c xof_prng.c FromNIST/rng.c \
                kat/KEM_AlgorithmInstance.c
COMMON := $(addprefix $(REF)/,$(COMMON_NAMES))
REFERENCE := $(COMMON) $(REF)/auxfunc.c $(REF)/ntl.c $(REF)/kat/drng.c
CANDIDATE := $(COMMON) $(BASE)/glue/BIKE_v2_$(LEVEL)/auxfunc.c \
             $(BASE)/glue/BIKE_v2_$(LEVEL)/ntl.c \
             $(BASE)/glue/BIKE_v2_$(LEVEL)/drng.c $(BASE)/asm/sm3.S
SHARED := $(ROOT)/vendor/ngcc-opt-aarch64/_shared/sm3
ALL_INPUTS := $(BASE)/tools/Makefile $(wildcard $(BASE)/tools/*.[chS]) $(BASE)/poly/ntl_core.inc \
              $(wildcard $(REF)/*.h) $(wildcard $(REF)/kat/*.h) \
              $(wildcard $(BASE)/glue/BIKE_v2_$(LEVEL)/*.[ch]) \
              $(SHARED)/xof.h $(SHARED)/aux_helpers.inc $(SHARED)/drng_batch.h \
              $(SHARED)/drng_helpers.inc $(SHARED)/kernel.inc $(SHARED)/ring.inc

.PHONY: authorize all check extended
authorize:
	@test "$(PARENT_RUNTIME_AUTHORIZED)" = 1 || \
	  { printf '%s\n' 'Parent runtime authorization required'; exit 1; }
	@case "$(LEVEL)" in 128|256|512) ;; *) exit 1 ;; esac
	@mkdir -p "$(OUT)"

all: authorize $(OUT)/poly $(OUT)/abi $(OUT)/reference $(OUT)/candidate

$(OUT)/ref_ntl.o: $(REF)/ntl.c $(ALL_INPUTS) | authorize
	$(CC) $(CPPFLAGS) $(CFLAGS) -Dntl_add=ref_ntl_add \
	  -Dntl_mod_mul=ref_ntl_mod_mul -Dntl_mod_inv=ref_ntl_mod_inv \
	  -Dntl_split_polynomial=ref_ntl_split_polynomial -c $< -o $@

$(OUT)/poly: $(OUT)/ref_ntl.o $(ALL_INPUTS) | authorize
	$(CC) $(CPPFLAGS) $(CFLAGS) $(BASE)/tools/poly_oracle.c \
	  $(BASE)/tools/rotation_probe.c $(BASE)/glue/BIKE_v2_$(LEVEL)/ntl.c \
	  $(OUT)/ref_ntl.o $(LDLIBS) -o $@

$(OUT)/abi: $(ALL_INPUTS) | authorize
	$(CC) $(CPPFLAGS) $(CFLAGS) $(BASE)/tools/abi_probe.c \
	  $(BASE)/tools/abi_probe.S $(BASE)/glue/BIKE_v2_$(LEVEL)/ntl.c \
	  $(BASE)/asm/sm3.S $(LDLIBS) -o $@

$(OUT)/reference: $(REFERENCE) $(ALL_INPUTS) | authorize
	$(CC) $(CPPFLAGS) $(CFLAGS) $(BASE)/tools/protocol_probe.c \
	  $(REFERENCE) $(LDLIBS) -o $@

$(OUT)/candidate: $(CANDIDATE) $(ALL_INPUTS) | authorize
	$(CC) $(CPPFLAGS) $(CFLAGS) $(BASE)/tools/protocol_probe.c \
	  $(CANDIDATE) $(LDLIBS) -o $@

check: all
	$(OUT)/poly
	$(OUT)/abi
	$(OUT)/reference > $(OUT)/reference.bin
	$(OUT)/candidate > $(OUT)/candidate.bin
	cmp $(OUT)/reference.bin $(OUT)/candidate.bin
	@printf '%s\n' 'PROTOCOL_TRANSCRIPT_PASS'

extended: check
	$(OUT)/poly --exhaustive
