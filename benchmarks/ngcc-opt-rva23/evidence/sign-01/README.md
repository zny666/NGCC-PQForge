# Aigis-Sig+（sign-01） RVA23 优化证据

[English](<README-en.md>)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Aigis-sig1 | 2.62x | 90 |
| Aigis-sig2 | 2.83x | 90 |
| Aigis-sig3 | 3.06x | 90 |

- **决定**：PROMOTE（3/3 参数达标（2.65–3.06×，完整 KAT））。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/sign-01/`）。
- **实测平台**：SpacemiT K3，VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：完整证据包 148 成员、892467 字节，sha256 `0201da556bd62e10f6862cad5fa321bb71075e4490a2fecea33d52c6192b9eb0`。按 ≤100KB/算法政策存工作区外缓存：宿主机 `<host-cache>/rva23/sign-01/`，板卡 `<board-cache>/aigis-sig-1/`。

## 说明

3/3 参数达标（2.65–3.06×，完整 KAT）。组件：共享硬件 SM3（auxfunc+drng）+ 无 malloc 链式 pseudoXOF + RVV 32 位 NTT/invNTT（q=4171777，SEW=32 vmulh 借位 Montgomery，小层跨块向量化，200 轮差分含 2^25 范围逐位一致）。

K3 平台约束见[优化说明](../../../../docs/zh/optimization.md#rva23-与-k3)，共享内核位于 `vendor/ngcc-opt-rva23/_shared/`。
