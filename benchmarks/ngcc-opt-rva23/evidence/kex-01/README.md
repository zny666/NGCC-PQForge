# ADKEX（kex-01）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：部分 PROMOTE（1/3 参数达标：ADKEX-512 = 3.05× pass；ADKEX-128 = 2.26×、ADKEX-256 = 2.39× 如实记录 below_target，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kex-01/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：149 成员、0.8MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/adkex-1/`，板卡 k3-p213 `~/pqf-rva23-archive/adkex-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| ADKEX-128 | pass | 2.26× | below_target |
| ADKEX-256 | pass | 2.39× | below_target |
| ADKEX-512 | pass | 3.05× | pass |

## 组件与结论

- 与 DKEM 同源：硬件 SM3（主要收益，~65% 软件 SM3 → 共享 K3 硬件 SM3）+ Ding NTT（Montgomery + Barrett）。
- ADKEX-512 前向无中间 Barrett（与 DKEM-512 不同），用 `pqf_dke_ntt_512_7681`。
- 差分：2 模式 × 300 × 2 变换逐位一致。
- 128/256 below_target：剩余为 poly/采样/打包分散开销，无单一可压缩热点。
