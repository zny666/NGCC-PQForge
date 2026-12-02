# NGCC uniform build: kem-33 QUBE (reference implementation)
NGCC_ID   := kem-33
NGCC_TYPE := kem
NGCC_ALG  := QUBE
include ../api/link_rules.mk

REF := Implementations/Reference_Implementation
NGCC_KAT_DIR := Test_Vectors

# Source list from each instance's CMakeLists.txt (COMMON_SRCS + REF_SRCS +
# API_PKC_SRCS; lib/api_pkc holds the official drng.c/auxfunc.c, auxfunc.c
# differing only by line endings). test/ holds the drivers. src/common/kem.c
# draws from drng_algorithm.
# The API header is src/common/kem_qube.h (not KEM_AlgorithmInstance.h) and
# defines ALGORITHM_INSTANCE "qube"; the candidate's KAT_KEM.c appends
# "_<PARAM_SECURITY>" to the file name, so the shim is given the full
# instance name to match KAT_KEM_qube_<N>.txt in Test_Vectors.
# KAT binding: all five profiles use the published vectors located in the
# official archive's Reference_Implementation/qube-*/KAT directories.
# The archive's top-level vectors belong to a different implementation
# profile. tools/repair_qube_reference_vectors.py records their source pin,
# published checksums and the 180 unchanged reference source files.
QUBE_SRCS := src/common/code.c src/common/crypto_memset.c src/common/fft.c src/common/kem.c \
             src/common/kem_qube.c src/common/symmetric.c \
             src/ref/gf.c src/ref/gf2x.c src/ref/parsing.c src/ref/qube.c src/ref/reed_muller.c \
             src/ref/reed_solomon.c src/ref/vector.c \
             lib/api_pkc/auxfunc.c lib/api_pkc/drng.c

# label, security level
define QUBE
SRCS_$(1) := $(QUBE_SRCS)
INC_$(1)  := -Isrc/$(1)/src/common -Isrc/$(1)/src/ref -Isrc/$(1)/lib/api_pkc
SHIMDEFS_$(1) := -DNGCC_INSTANCE_HEADER='"kem_qube.h"' -DNGCC_INSTANCE='"qube_$(2)"'
$$(eval $$(call ngcc_instance,$(1),$(REF)/$(1)))
endef

$(eval $(call QUBE,qube-128,128))
$(eval $(call QUBE,qube-192,192))
$(eval $(call QUBE,qube-256,256))
$(eval $(call QUBE,qube-384,384))
$(eval $(call QUBE,qube-512,512))

include ../api/link_finish.mk

.PHONY: explain-kat
test: explain-kat
explain-kat:
	@echo "NOTE: QUBE reference modules use all five official reference-tree KATs (see README.md)"

build:
	mkdir -p build

.PHONY: exploit
exploit: | build
	$(CC) -std=c99 -O2 -ffunction-sections -fdata-sections -Wl,--gc-sections \
	  -I '$(REF)/qube-256/src/common' -I '$(REF)/qube-256/src/common/qube-256' \
	  -I '$(REF)/qube-256/src/ref' -I '$(REF)/qube-256/src/ref/qube-256' \
	  -I '$(REF)/qube-256/lib/api_pkc' -I '$(REF)/qube-256' \
	  -o build/reproduce_ct_sampler reproduce_ct_sampler.c \
	  '$(REF)/qube-256/src/common/symmetric.c' '$(REF)/qube-256/src/common/crypto_memset.c' \
	  '$(REF)/qube-256/lib/api_pkc/auxfunc.c'
	build/reproduce_ct_sampler
