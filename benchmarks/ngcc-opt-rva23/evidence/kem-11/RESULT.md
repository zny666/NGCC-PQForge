# COMPASS-KEM（kem-11） RVA23 优化证据

[English](<RESULT-en.md>)

- **决定**：PROMOTE（4/4 参数达标（2.73–3.28×，完整 KAT））。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-11/`）。
- **实测平台**：SpacemiT K3，VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：完整证据包 163 成员、661291 字节，sha256 `049ef332f62cd725b3cfbb7238e2983eabe79449ff197742c70a9583b83fe895`。按 ≤100KB/算法政策存工作区外缓存：宿主机 `~/pqforge-evidence-cache/rva23/kem-11/`，板卡 `~/pqf-rva23-archive/compass-kem-1/`。

## 说明

4/4 参数达标（2.73–3.28×，完整 KAT）。共享硬件 SM3（auxfunc+drng）单组件即达全部目标。

K3 平台约束见[优化说明](../../../../docs/zh/optimization.md#rva23-与-k3)，共享内核位于 `vendor/ngcc-opt-rva23/_shared/`。
