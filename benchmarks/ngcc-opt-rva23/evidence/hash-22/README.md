# Pavelor（hash-22）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（3/3 参数 target：Pavelor-512 = 9.52×、Pavelor-768 = 9.45×、Pavelor-1024 = 11.85×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-22/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：146 成员、5.3MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/pavelor-1/`，板卡 k3-p213 `~/pqf-rva23-archive/pavelor-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Pavelor-512 | pass | 9.52× | target |
| Pavelor-768 | pass | 9.45× | target |
| Pavelor-1024 | pass | 11.85× | target |

## 组件与结论

- **硬件 AES 单轮**（zvkned）：Pavelor 的 paff 置换为 20 块状态 × 24 轮，每轮 19 次 `aesenc`（SubBytes→ShiftRows→MixColumns→AddRoundKey）+ 块 7 注入轮常数。参考用 256 项 S 盒 + 逐字节 GF 乘标量实现单轮；overlay 将每次 `aesenc` 替换为 `pqf_pavelor_aesenc`（`asm/pavelor.S`）：`vsetivli 4,e32,mf2` 载入 msg/key 各 16 字节，`vaesem.vs` 单指令完成中间轮，存回。
- 19 aesenc × 24 轮 = 456 次单轮/置换，硬件单指令替代数十条标量查表/乘加，收益显著（9.5–11.9×）。
- 字表 AES 回退保留于 `_shared/aes/`（无 zvkned 硬件时保底）。
- 差分：3 参数 × 非字节对齐位长逐位一致；完整 KAT 通过。
