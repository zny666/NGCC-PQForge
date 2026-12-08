# C Hash（hash-03）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（2/2 参数 target：CHash_512 = 5.47×、CHash_1024 = 5.49×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-03/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：128 成员、3.6MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/chash-1/`，板卡 k3-p213 `~/pqf-rva23-archive/chash-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| CHash_512 | pass | 5.47× | target |
| CHash_1024 | pass | 5.49× | target |

## 组件与结论

- **整轮 nibble SPN 向量化**（e8）：SBOX 16 项 vrgather（384 nibble 分 3×128 块 m4）；9 次行混合 vxor（m2）+ 列常量；6 行×4 子轮 L/R 线性变换（T1=L^R rotl P1 vrgather，L^=T1，R=rotr1(R^T1)，m1）；轮常数注入。
- 参考为逐 nibble 标量 SPN（384 nibble × 28 轮），RVV e8 单指令处理 128–256 nibble，收益显著。
- 差分：2 参数 × 150 次（含非字节对齐位长）300 次逐位一致。
