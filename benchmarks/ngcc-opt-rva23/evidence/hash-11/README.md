# Garnet（hash-11）RVA23 优化证据（最终确认）

- **决定**：诚实归档 below_target（Garnet_512_Cap1024 = 1.72×，完整 KAT 通过；其余 7 个容量变体未优化）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-11/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu6 绑核，Bianbu gcc 15.2.0。RVA23U64 子集（含 zvkned）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（sha256 核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 6`，完整 KAT。
- **归档**：108 成员、1.8MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/garnet-1/`，板卡 `~/pqf-rva23-archive/garnet-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Garnet_512_Cap1024 | pass | 1.72× | below_target |

## 组件与结论

- Garnet 为 AES 型 SPN 海绵：每轮 subword（16 个独立 AES 单轮）→ mix_column → add_constant → mix_diagonal，状态 16×128bit。
- **墙钟剖面（pcprof）**：参考 `permutation_p_4x4`（含内联 subword/mix_column）占 **70.2%**、`mix_diag_quad` 占 **12.8%**。
- **subword 硬件 AES**（`asm/garnet.S` `pqf_garnet_subword`，zvkned）：参考 T-table `aesround` 恰为标准 AES 中间轮，16 个标量轮（256 次 T-table 查表）折叠为单条 `vaesem.vs`（e32 m8，16 块，轮密钥 .vs 广播）。单独贡献 1.43×。
- **mix_column 向量化**（`pqf_garnet_mixcol`）：GF(2^128) 循环矩阵 [2,3,1,1]，4 列并行（连续 64 字节块），128bit xtime 用 e64 m2 + `vslideup/vslidedown` 处理 lo→hi 进位与掩码归约（poly 0x87）。subword+mix_column 合计 1.72×。
- **mix_diagonal 向量化已测试但回退**：对角四元组需 6 次 `vrgather` 旋转 + 掩码 xtime，开销超过 K3 标量核（~3.75 IPC）对 4 元组 GF128 混合的效率，实测由 1.72× 降至 1.32×，故保留标量 `mix_diag_quad`。
- 结论：Garnet 的 AES 轮适合 zvkned，但小状态 GF(2^128) 混合在 K3 上标量更高效，端到端 1.72×（below_target，诚实归档）。
