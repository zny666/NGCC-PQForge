# Phoenix Independent Wide-Output Instances

[中文](README.md)

Official `Phoenix-SM3-384f/384s/512f/512s` nodes are 48 or 64 bytes, while the reference SM3 output is 32 bytes. The four official instances retain explicit restricted behavior. Independent experimental instances use `Phoenix-SM3-<parameter>-PQForge-Wide-v1` identities and are not compatible with the official vectors.

The experimental implementation defines `MGF1-SM3(input, n)` by concatenating `SM3(input || BE32(counter))` and truncating the result to n bytes, with counter starting at 0. The wide output `Expand` is:

```text
Expand(domain, digest, n) =
  MGF1-SM3("PQForge/Phoenix/SM3Wide/v1/" || domain || BE16(n) || digest, n)
```

PRF uses the label `PRF`, message randomization uses `R`, and F/H/T tree nodes use `THASH`. The first two kinds of digest come from SM3 and HMAC-SM3, respectively; tree nodes first produce a 32-byte digest and then expand it. The MGF1 counters in Hmsg and H2 start at 0. This definition retains parameter sizes and tree structure, but changes public keys, signatures and KATs.

Expanding to 48/64 bytes does not increase the underlying SM3 security strength. Experimental security levels remain unevaluated and do not inherit the official 384/512-bit claims. Official vectors are preserved; experiments use separate local KATs.

Existing checks include 129 independent OpenSSL primitive cases per parameter, signature round trips and abnormal inputs, independent ASan checks, reseeding consistency, complete deterministic comparisons using OpenSSL expansion, and one local KAT per instance with a fixed seed and a 73-byte message. See [per-parameter records](../../../tests/results/ngcc/verification.json) for execution status and module bindings, and [NGCC](../../../docs/en/ngcc.md) for acceptance policy.
