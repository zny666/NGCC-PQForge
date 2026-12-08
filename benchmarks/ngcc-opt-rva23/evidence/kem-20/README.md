# MAMBA-Frost（kem-20）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（10/10 参数 target：16.74–27.08×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-20/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：282 成员、8.9MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/frost-2/`，板卡 k3-p212 `~/pqf-rva23-archive/frost-2/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | e2e | 参数 | e2e |
|---|---:|---|---:|
| MAMBA-Frost-128 | 18.52× | MAMBA-Frost-CC-128 | 17.40× |
| MAMBA-Frost-192 | 19.15× | MAMBA-Frost-CC-192 | 18.01× |
| MAMBA-Frost-256 | 20.29× | MAMBA-Frost-CC-256 | 19.02× |
| MAMBA-Frost-384 | 27.08× | MAMBA-Frost-CC-384 | 25.03× |
| MAMBA-Frost-512 | 16.74× | MAMBA-Frost-CC-512 | 17.82× |

（全部 KAT pass、target。）

## 组件与结论

- **硬件 AES-128/256 ECB**（zvkned，`asm/aes_ecb.S`）：8 块/迭代 e32 m4，替代参考逐块 Cipher。
- **向量化矩阵乘加**（`asm/macrify.S` `pqf_frost_muladd_row`，e16 m8 `vmul.vx`）：`frost_mul_add_sa_plus_e` 的生成-乘热点。
- **组件剖面核实（pcprof ITIMER_PROF 采样）**：Frost-384 优化前 `frost_mul_add_sa_plus_e` 占 **94.6%**，AES 仅 1.15%、SHAKE 可忽略。**修正此前「矩阵算术与 SHAKE 行生成主导」的归因——实为矩阵乘加独大，SHAKE 非瓶颈。**
- 关键：128/192/256/384 走 **MATERIALIZED** matmul 路径（仅 512 定义 `FROST_U16_STREAMING_MATMUL`）。参考 MATERIALIZED 内层为跨步 `A[j*N+i]` 点积（缓存不友好）；**重排为 k/j/i 序**使 A 行 j 与 out 行 k 连续，内层 i 循环即 `out[k*N+i] += A[j*N+i]*sp`，用 `pqf_frost_muladd_row` 向量化。uint16 回绕加法满足交换/结合律，重排数学等价（KAT 证实）。
- 此前仅优化 AES（占 1%）故 Frost-384 仅 2.43× below_target；向量化 94.6% 的矩阵乘加后跃升至 27×，全 10 参数 target。
- 差分：完整 KAT 通过（10 参数）。
