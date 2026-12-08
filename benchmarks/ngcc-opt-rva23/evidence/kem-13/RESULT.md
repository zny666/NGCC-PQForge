# DKEM（kem-13）RVA23 优化证据（最终确认）

[English](<RESULT-en.md>)

- **决定**：部分 PROMOTE（1/3 参数达标：DKEM-512 = 3.01× pass；DKEM-128 = 2.17×、DKEM-256 = 2.27× 如实记录 below_target，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-13/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：149 成员、0.57MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/dkem-1/`，板卡 k3-p213 `~/pqf-rva23-archive/dkem-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| DKEM-128 | pass | 2.17× | below_target |
| DKEM-256 | pass | 2.27× | below_target |
| DKEM-512 | pass | 3.01× | pass |

## 组件与结论

- **硬件 SM3（主要收益）**：端到端 ~65% 为软件 SM3（auxfunc.c/drng.c static sm3_bit_compress，NGCC 变体）→ 共享 K3 硬件 SM3（5.6×）。
- **Ding NTT**：Montgomery 借位技巧 + Barrett 逆 NTT；DKEM-512（q=7681）前向 len=64/8 层后额外全数组 Barrett（`_br` 变体）。NTT 单独仅 ~1.05×（SM3 主导）。
- 差分：2 模式 × 300 × 2 变换逐位一致。
- **128/256 below_target**：硬件 SM3 + NTT 后剩余为 poly 加减/约简、采样、打包等分散开销（basemul 仅 ~2%），无单一可压缩热点，如实记录。
