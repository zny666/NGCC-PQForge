# CTL validation

[中文](README.md)

The new polynomial path is enabled for CTL-3329-2048. The two smaller
parameter sets retain their original kem3329 implementation.

`differential.py --work FRESH_CACHE_DIRECTORY --execute` checks the
original scalar functions against assembly/glue: convolution, modulo-2^64
Karatsuba, full-one convolution and in-place output, signed wide multiply,
tail lengths, guards, modular aliases, allocation failure, and exact
decoded bit strings.

`protocol.py --baseline BASELINE_MODULE_ROOT --optimized OPTIMIZED_MODULE_ROOT
--output FRESH_CACHE_DIRECTORY` compares all KEM bytes and lengths,
seed reset, damaged ciphertexts, short ciphertexts, and return codes.

All three tested modules passed the full frozen KAT, protocol comparison,
and leaf ABI preservation. The selected largest module has identical
bytes to that validated module. Karatsuba uses a 96 KiB call-local stack
workspace; the native validation process has an 8176 KiB stack allowance.
Consumers must provide sufficient stack space for that workspace.

Serial paired measurements use 10 samples × 3 batches. The campaign
cache `round2-resume/kem-12/` retains the original configurations, all
attempts, build receipts, full KAT, protocol bytes and timing samples.
