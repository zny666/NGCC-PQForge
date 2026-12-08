# RVA23 optimization target

[中文](README.md)

See the [complete index](../CANDIDATES-en.md) for candidate IDs and algorithm names. Future integrations use the same candidate IDs as `ngcc/`.

Selected RISC-V target: the ratified RVA23 application profile, using the
RVA23U64 user-mode ISA requirements for this user-space cryptography library.
An implementation must declare its compiler ISA/ABI settings and optional
cryptographic extensions. Vector kernels should support the profile's scalable
vector model and state any additional vector-length assumptions explicitly.

This directory reserves the target and currently contains no optimized
algorithm implementation. PQForge reports RVV unavailable and uses scalar
implementations. A `riscv64` processor name alone does not establish RVA23
compliance; an optimized build will require explicit toolchain and target
capability verification before enabling a backend.

Future code belongs under the NGCC candidate ID and backend name. Each backend
must provide same-interface scalar comparisons, KAT and differential tests,
and measurements on the declared RVA23 target.
