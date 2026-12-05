# BiT-256 AArch64 evidence

The N=512 incomplete NTT uses an eight-lane AArch64 butterfly for blocks of at least eight; scalar tails, twiddle tables, reduction cadence and the two-coefficient product are preserved. BiT128 sources and its default configuration remain byte-exact.

Complete keygen/sign/verify wall mean and median reductions are 3.66% and 3.38%; process CPU reductions are 4.14% and 3.62%. Three paired batches retain 30 samples each. end_to_end sums the three complete operations for each sample.

100 complete generated KAT records per side match exactly. Official submitted vectors were not compared. Independent parent checks reconstruct all 90 formal checksums per side from exact keys, secrets, signatures and DRNG records. The ordinary O2 build passes 202 paired API checks, 768 independent integer checks and a binary transcript with 12 API cases, 48 cross-verifications, 240 failures and 256 signed NTT pipelines. Exact flags, source closure, symbols and native dependencies are verified.

The lane's complete selected C sources and harness pass ASan/UBSan without exclusions; assembly and system libraries are uninstrumented. See original result.json for the full scope.

[Parent review](parent-review.json) | [Ordinary build](parent/verified.json) | [Integer/API records](parent/integer-api.json) | [Raw samples](raw/) | [Generated KATs](generated-kat/) | [Publication](publication.json)

Original source and manifest bytes are preserved. artifact-origins.json binds each copied file to its cache source; manifest.json hashes every archive file except itself. Binary and transcript identities retained in cache are in publication.json.
