# PolarLAC（kem-30）RVA23 优化证据（最终确认）

[English](<RESULT-en.md>)

- **决定**：部分 PROMOTE（2/5 参数达标：POLARLAC-512 = 2.766×、POLARLAC-512-Star = 2.627×，均 pass；POLARLAC-128 = 2.252×、POLARLAC-256 = 2.166×、POLARLAC-Light = 2.160× 如实记录 below_target）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-30/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验；板上无其他计算负载。全部 5 参数统一确认（含 polar 译码内核的最终模块）。
- **归档**：完整证据包 187 成员、1.04MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/polarlac-2/`，板卡 k3-p212 `~/pqf-rva23-archive/polarlac-2/`。早期 2 参数确认包 `polarlac-1/` 保留于缓存（被本次统一运行取代）。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| POLARLAC-128 | pass | 2.252× | below_target |
| POLARLAC-256 | pass | 2.166× | below_target |
| POLARLAC-512 | pass | 2.766× | pass |
| POLARLAC-512-Star | pass | 2.627× | pass |
| POLARLAC-Light | pass | 2.160× | below_target |

## 组件与结论

- **NTT/invNTT**：SEW16 Montgomery 借位技巧内核（q=257/769，N=256/512/1024，不完整变换 minlen 2/4/8），len≤8 层跨块 strided 向量化；int16 回绕语义与参考逐位一致。
- **点积/伴随**：2×2（N=256）、4×4（N=512）、8×8（N=1024）Karatsuba base_mul 全向量化；8×8 用栈 spills + 死寄存器回收为 k 累加器（按 i 分组配对序保证生存期）；伴随精确反序 + vrgather（vd≠vs2）。
- **polar SC 译码**：f（min-sum）/g（(1-2u)a+b）e64 内核，9 处 beta 循环替换；译码调度/位递归/编码/打包逐字保留。
- **SM3**：共享硬件压缩（草案编码）+ 包装字访问特化（bswap32 输出/长度字，保留参考 `(block_num>>32)<<9` 长度语义）。
- **FFT 不采用**：RVV combine 内核单独微基准 1.74×，但参考 FFT 在上下文中 gcc 代码生成更优，整体仅 1.02–1.04×；内核与验证记录存 `_shared/fft/`。
- **below_target 分析（128/256/Light）**：剩余耗时由 FFT（~34%，实测向量化仅 1.02–1.04×，K3 宽标量核上参考代码已近最优）与硬件 SM3（~12%，170ns/block 硬件极限）主导；NTT/点积/伴随/译码/矩阵路径均已向量化并差分验证。无算法级改动难以再压缩 10–15% 达到 2.5×，如实记录。
- 差分验证：5 参数 × 1600 次全 int16 域随机试验（NTT/intt/点积/伴随/拒绝分数）+ SM3 包装 900 次 + polar 译码 5×400×2（含全 int64 域 LLR）全部逐位一致。
- K3 平台约束见[优化说明](../../../../docs/zh/optimization.md#rva23-与-k3)。
