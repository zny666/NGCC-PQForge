# Vedak-512 AArch64 Hash Evidence

Bytewise nibble substitution over 40 state words uses an AArch64 leaf; the rest of the hash API remains unchanged.

Paired complete hash API measurements use 56-byte messages, 30 samples in each of three batches per side and 256 calls per sample. All 90 paired public checksums agree; every sample is retained. The hash and end_to_end rows describe the same measured complete hash call, not a sum of separate stages.

Wall mean/median reductions: 37.17% / 37.20%. CPU mean/median reductions: 37.17% / 37.12%. P95 uses linear interpolation; standard deviation is the sample statistic. Timing is single-threaded without hard CPU affinity.

Both generated KAT files are archived for each side with SHA-256 hashes: 4097 complete-message records plus three large-message records. Generated files agree exactly; official submitted-vector comparison was not performed. NOKAT/exit 2 from generation is distinct from a parity failure. Parent source, correctness, timing and ordinary-build verification must all pass. Sanitizer receipts describe only their actual harness scope; assembly is not sanitizer-instrumented.

Vedak accepted cache C source retains its original CRLF bytes. The parent published C source differs only by CRLF-to-LF normalization. Both source versions and their distinct SHA-256 receipts are archived separately.

[Parent review](parent-review.json) | [Ordinary build binding](parent/verified.json) | [Raw samples](raw/) | [Generated KATs](generated-kat/) | [Source and proof receipts](lane/) | [Publication](publication.json)

Archived sealed files are copied byte-for-byte, including original line endings. Binary modules and full project archives remain at the cache paths recorded in publication.json; artifact-origins.json maps repository copies to their original files. manifest.json hashes every archived file except itself.
