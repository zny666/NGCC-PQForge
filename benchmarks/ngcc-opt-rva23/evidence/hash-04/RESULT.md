# CHAMP（hash-04）RVA23 优化证据（最终确认）

[English](<RESULT-en.md>)

- **决定**：PROMOTE（2/2 参数达标：CHAMP-512 = 3.03× pass、CHAMP-1024 = 3.63× target，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-04/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：130 成员、3.6MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/champ-2/`，板卡 k3-p212 `~/pqf-rva23-archive/champ-2/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| CHAMP-512 | pass | 3.03× | pass |
| CHAMP-1024 | pass | 3.63× | target |

## 组件与结论

- CHAMP 为 GL(2,F_p) Cayley 图游走哈希：每字节乘预计算 2×2 矩阵（8 mulmod + 4 addmod），末尾对 4 个状态分量求模逆后拼接。p 为伪梅森素数（512: 2^128−15449；1024: 2^256−36113）。
- **融合 mulmod 汇编**（`asm/gen_champ.py → asm/champ.S`，纯标量 mul/mulhu）：竖式乘法 + 伪梅森折叠归约全部寄存器化，无中间内存往返。
- **二叉扩展欧几里得求逆**（替代 Fermat 加法链）：CHAMP 是**公开输入哈希**，求逆输入无秘密，可用变时二叉 Euclid（~256/512 次移位/减法）替代定时 Fermat（~162/300 次完整 mulmod）。实测 invmod：512 由 3732ns→1277ns（2.9×），1024 由 ~61µs 级大幅下降。
- **组件剖面核实（clock_gettime 微基准，非运算计数估算）**：参考 CHAMP-1024 求逆占 **82.5%**（4×invmod/CryptHash）、吸收 18.9%；优化后 CHAMP-512 求逆占 59.3%、吸收 41.1%（mulmod128 占 93%）。此前 "~80%/~59%" 为按 mulmod 次数估算，现经实测剖面证实并修正口径。
- 求逆改用二叉 Euclid 后，CHAMP-512 由 2.41× below_target 提升至 3.03× pass，CHAMP-1024 由 3.11× pass 提升至 3.63× target。
- 差分：2 参数 × 500 次（含非字节对齐位长、随机消息、越界守卫）逐位一致；完整 KAT 通过。
