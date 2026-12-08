# Repaired Garnet KATs

[中文](README.md)

The two 1024 labels share the repaired reference configuration. The repair restores full-state Davies–Meyer feed-forward for complete and final padded blocks; the submitted implementation omitted the old rate portion.

An independent portable path first reproduces published `Garnet_1024` vectors, then generates repaired local expectations. Each label covers 4097 short messages and three 1 MiB messages. Both original vector sets are retained. The 1 GiB and million-iteration expectations were not regenerated for the repaired implementation; old expectations are removed from its current manifest and are outside repaired validation coverage.

Generation uses `tools/generate_garnet_repaired_kats.py`, with manifest binding checked by `tools/repair_garnet_local_vectors.py`. See [per-parameter records](../../../tests/results/ngcc/verification.json) for execution status and [NGCC](../../../docs/en/ngcc.md) for independent generation/replay acceptance.
