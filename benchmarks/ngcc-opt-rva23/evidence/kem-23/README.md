# Mito（kem-23）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（9/9 参数 target：4.74–8.40×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-23/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验（clean 重跑，无并发争用）。
- **归档**：252 成员、5.5MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/mito-1/`，板卡 k3-p213 `~/pqf-rva23-archive/mito-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Mito-1-128 | pass | 4.84× | target |
| Mito-1-256 | pass | 5.74× | target |
| Mito-1-512 | pass | 8.09× | target |
| Mito-1-E-128 | pass | 4.74× | target |
| Mito-1-E-256 | pass | 6.39× | target |
| Mito-1-E-512 | pass | 7.44× | target |
| Mito-2-E-128 | pass | 5.26× | target |
| Mito-2-E-256 | pass | 6.67× | target |
| Mito-2-E-512 | pass | 8.40× | target |

## 组件与结论

- Mito 为基于 GF(2)[x]/(x^n−1) 环乘的码基 KEM。参考 `gf2x.c` 的 Karatsuba 基例 `schoolbook_mul` 为逐比特移位/掩码异或（每字 64 比特 × n 字），是环乘热点。
- **zvbc 无进位乘**（`asm/gf2.S → _shared/gf2/clmul.S`）：`schoolbook_mul` 改为 `pqf_clmul_acc(c+i+j, a[i], b[j])`（vclmul/vclmulh 一次完成 64×64→128 GF(2)[x] 乘积并异或累加），内层运算量降 64×；Karatsuba 阈值由 16 降至 8 以减少递归。9 参数共用同一 `gf2x.c`（逐位一致），单胶水覆盖。
- PARAM_N 越大（512 级 n≈10⁵）环乘占比越高，收益越大（8.4×）。
- 差分：4 个代表参数（VN=161/241/1021/1661）× 60 次随机/稀疏输入 `vect_mul_1` 逐位一致。
