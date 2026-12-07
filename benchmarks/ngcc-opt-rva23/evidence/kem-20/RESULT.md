# MAMBA-Frost（kem-20）RVA23 优化证据（最终确认）

- **决定**：PROMOTE（9/10 参数达标：Frost-128 3.44× pass、192 8.99×、256 5.02×、512 14.65× target；CC-128 3.34× pass、CC-192 9.08×、CC-256 5.12×、CC-384 3.09× pass、CC-512 17.36× target；Frost-384 = 2.43× 如实记录 below_target，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-20/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：269 成员、8.9MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/frost-1/`，板卡 k3-p213 `~/pqf-rva23-archive/frost-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| MAMBA-Frost-128 | pass | 3.44× | pass |
| MAMBA-Frost-192 | pass | 8.99× | target |
| MAMBA-Frost-256 | pass | 5.02× | target |
| MAMBA-Frost-384 | pass | 2.43× | below_target |
| MAMBA-Frost-512 | pass | 14.65× | target |
| MAMBA-Frost-CC-128 | pass | 3.34× | pass |
| MAMBA-Frost-CC-192 | pass | 9.08× | target |
| MAMBA-Frost-CC-256 | pass | 5.12× | target |
| MAMBA-Frost-CC-384 | pass | 3.09× | pass |
| MAMBA-Frost-CC-512 | pass | 17.36× | target |

## 组件与结论

- **AES-128/256 ECB**：参考逐块 Cipher（SubBytes/ShiftRows/MixColumns/AddRoundKey 标量）→ RVV zvkned `vaesz.vs`+`vaesem.vs`×(Nr-1)+`vaesef.vs`，8 块/迭代（e32 m4）。密钥扩展 schedule 布局与 free 逐字保留。
- 差分：200 次随机密钥/明文（含奇数/大块数）AES-128+256 schedule 与 ECB 逐位一致。
- **Frost-384 below_target 分析**：AES 优化后剩余耗时由矩阵算术（frost_macrify uint16 点积）与 SHAKE 行生成主导，需独立的矩阵/SHAKE 内核（ARM 侧有 NEON gemm/shake_rows8/缓存），列为后续工作。
