# Scloud+（kem-35）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（9/15 参数达标：AES×5 全部 target（zvkned 硬件 CTR，8.255–13.117×），SM3 128/256/384/512 pass；SM3-192 = 2.494× 与 SHAKE×5 1.077–1.352× 如实记录 below_target）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-35/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验；板上无其他计算负载。AES×5 于硬件 CTR 升级后重新确认（`plan-aeshw.json`）；SHAKE×5 于字存储 squeeze/absorb + RVV 矩阵升级后重新确认（`plan-shake.json`）；SM3 行沿用全 15 参数确认运行（`plan.json`）。
- **归档**（完整证据包存工作区外缓存，见 `archive.json`）：
  - 全 15 参数：365 成员、13.1MB，sha256 `56f88a5057aa207abb1091a290ce93a06b9f74a97ba7e7c2358713f1cfdd3799`；宿主机 `~/pqforge-evidence-cache/rva23/scloud-plus/`，板卡 `~/pqf-rva23-archive/scloud-plus-final/`（AES 行已被新归档取代）。
  - AES×5 硬件升级：187 成员、4.5MB，sha256 `95d85c17422995609062ffcefe6efa52f3f377892f18ed87ba2ab312115cb600`；宿主机 `~/pqforge-evidence-cache/rva23/scloud-plus-aeshw1/`，板卡 `~/pqf-rva23-archive/scloud-plus-aeshw1/`。
  - SHAKE×5 字存储升级：成员/哈希见 `archive.json` 第三项；宿主机 `~/pqforge-evidence-cache/rva23/scloud-plus-shake1/`，板卡 `~/pqf-rva23-archive/scloud-plus-shake1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Scloudplus-128-AES-packed10 | pass | 13.117× | target |
| Scloudplus-192-AES-packed10 | pass | 9.904× | target |
| Scloudplus-256-AES-packed10 | pass | 9.893× | target |
| Scloudplus-384-AES-packed10 | pass | 8.466× | target |
| Scloudplus-512-AES-packed10 | pass | 8.255× | target |
| Scloudplus-128-SM3-packed10 | pass | 3.019× | pass |
| Scloudplus-192-SM3-packed10 | pass | 2.494× | below_target |
| Scloudplus-256-SM3-packed10 | pass | 2.783× | pass |
| Scloudplus-384-SM3-packed10 | pass | 2.604× | pass |
| Scloudplus-512-SM3-packed10 | pass | 2.630× | pass |
| Scloudplus-{128..512}-SHAKE-packed10 | pass | 1.077–1.352× | below_target |

## 组件与结论

- **AES 家族**：zvkned 硬件 AES-128 CTR（`_shared/aes/hw_ctr.S`，`vaesz.vs/vaesem.vs/vaesef.vs`，8 块/迭代）+ RVV uint16 矩阵内核。FIPS-197 探针 + 300 次随机 CTR 差分一致。早期"zvkned SIGILL"为 `vrgather vd==vs2` 重叠误诊，批准编码实际可用。**无 zvkned 主机回退**：`_shared/aes/aes_word.c` 字表版（曾确认 3.571–4.305×，完整归档保留）。
- **SM3 家族**：8 路软件压缩（counter 批处理）+ 共享硬件 SM3 DRNG。SM3-192 距 2.5× 差 0.24%（两板一致），改进方向：sa 内核双行批处理（mbar=12 时摊薄 C 行 load/store）。
- **SHAKE 家族**：字访问 load64/store64 + 字级 absorb/squeeze 特化（33,712 次差分一致）+ RVV 矩阵 + 硬件 SM3 DRNG，1.077–1.352×。Keccak-f1600 4 路 RVV 内核已实现并差分验证（`_shared/keccak/`），但实测 0.90×：K3 向量单元 1 op/cycle，而标量核跑 XKCP 达 ~3.75 IPC（-O3 无改善），状态并行向量化理论上限仅 ~1.2×；置换占 44.6% 耗时不可压缩，Amdahl 上限 ~1.8×，如实记录 below_target。
- K3 平台约束（草案编码、vnsrl 编码问题、vnclip 寄存器/vtype 语义、厂商 march 与向量吞吐）见[优化说明](../../../../docs/zh/optimization.md#rva23-与-k3)。
