# COMPASS-SIG（sign-06） RVA23 优化证据

[English](<RESULT-en.md>)

- **决定**：PROMOTE（3/4 参数达标（128/256/384：2.52–3.01×）；512=2.492× 差 0.3% 如实记录 below_target）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/sign-06/`）。
- **实测平台**：SpacemiT K3，VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：完整证据包 166 成员、1039246 字节，sha256 `7a5566350aa5df8e381e11b205e20ac250304036e444b85e1a2d7e7232890122`。按 ≤100KB/算法政策存工作区外缓存：宿主机 `~/pqforge-evidence-cache/rva23/sign-06/`，板卡 `~/pqf-rva23-archive/compass-sig-1/`。

## 说明

3/4 参数达标（128/256/384：2.52–3.01×）；512=2.492× 差 0.3% 如实记录 below_target。组件：共享硬件 SM3 + RVV 32 位 NTT（q=2081281，N=256，200 轮差分逐位一致）。512 改进方向：rounding/packing 向量化。

K3 平台约束见[优化说明](../../../../docs/zh/optimization.md#rva23-与-k3)，共享内核位于 `vendor/ngcc-opt-rva23/_shared/`。
