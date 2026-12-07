# CHAMP（hash-04）RVA23 优化证据（最终确认）

- **决定**：PROMOTE（CHAMP-1024 pass 3.11×；CHAMP-512 below_target 2.41×，如实记录；完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-04/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：129 成员、3.6MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/champ-1/`，板卡 k3-p212 `~/pqf-rva23-archive/champ-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| CHAMP-512 | pass | 2.41× | below_target |
| CHAMP-1024 | pass | 3.11× | pass |

## 组件与结论

- CHAMP 为 GL(2,F_p) Cayley 图游走哈希：每输入字节乘一个预计算 2×2 矩阵（8 次 mulmod + 4 次 addmod），末尾对 4 个状态分量求模逆（Fermat a^(p-2)）后拼接。p 为伪梅森素数（512: 2^128−15449；1024: 2^256−36113）。
- **融合 mulmod 汇编**（`asm/gen_champ.py → asm/champ.S`，纯标量 mul/mulhu）：`pqf_champ_mulmod256/128` 将 operand-scanning 竖式乘法与伪梅森折叠归约全部置于寄存器，消除参考逐 limb 的内存往返与 32 位拆分 u64_mulhi；归约用 hi·c 折叠 + 至多一次条件减 p。
- **加法链求逆**：p−2 高位为连续 1（1024: 240 个；512: 112 个），以 b16=a^(2^16−1) 倍增链构造 a^(2^n−1)，再移位 16 位乘 a^L。mulmod 次数 1024 由 458 降至 ~300、512 由 248 降至 ~162。
- 56 字节基准下求逆占 ~80%（1024）/~59%（512）耗时，故 1024 收益更大。CHAMP-512 mulmod128 本身廉价（2×2 竖式），加法链与融合归约后达 2.41×，距 2.5× pass 阈差 ~4%，如实归档 below_target。
- 差分：2 参数 × 500 次（含非字节对齐位长与随机消息）逐位一致，并校验输出缓冲无越界。