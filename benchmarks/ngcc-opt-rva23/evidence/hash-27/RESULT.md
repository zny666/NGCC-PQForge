# Vedak（hash-27）RVA23 优化证据（最终确认）

[English](<RESULT-en.md>)

- **决定**：PROMOTE（3/3 参数 pass：Vedak-512 = 2.91×、Vedak-768 = 2.95×、Vedak-1024 = 2.89×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-27/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验（clean 重跑，无并发争用）。
- **归档**：147 成员、5.3MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/vedak-1/`，板卡 k3-p213 `~/pqf-rva23-archive/vedak-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Vedak-512 | pass | 2.91× | pass |
| Vedak-768 | pass | 2.95× | pass |
| Vedak-1024 | pass | 2.89× | pass |

## 组件与结论

- Vedak 为 40 字（u64，320 字节）状态的 SPN 置换海绵哈希，40 轮，每轮 apply_S/apply_L/apply_P/apply_AC。三参数共用同一置换，仅速率/容量不同。
- **三层向量化**（`asm/gen_vedak.py → asm/vedak.S`）：
  - apply_S：S 盒为 nibble-wise（高低 nibble 各经同一 4 位置换 P4v），16 项 vrgather 替代逐字节 256 项查表（e8 条带化 320 字节）；
  - apply_L：每列 10×10 GF(2) 异或矩阵，状态行恰为连续 4 字 e64 m1 向量，10 行 vxor 子集一次处理 4 列；
  - apply_P：行内字置换 PI（e64 vrgather）+ ALPHA 条件 swap32（掩码 vror64 by 32）+ RHO×4 的 rotr32 半字（e32 vror，zvbb）。
- **消除定长标量开销**：逐比特 MSB-first 填充循环改 memcpy + 末字节掩码（位等价）；load64_be/store64_be 改 memcpy+bswap64。此项将加速由 ~2.5× 提升至 ~2.9×。
- 差分：3 参数 × 300 次（含非字节对齐位长与随机消息）900 次逐位一致，并校验输出缓冲无越界。
