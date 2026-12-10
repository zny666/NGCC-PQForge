# Mito（kem-23）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（9/9 参数 target：7.23–9.36×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-23/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验（clean 重跑，无并发争用）。
- **归档**：252 成员、5.5MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/mito-1/`，板卡 k3-p213 `~/pqf-rva23-archive/mito-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Mito-1-128 | pass | 7.27× | target |
| Mito-1-256 | pass | 7.24× | target |
| Mito-1-512 | pass | 9.02× | target |
| Mito-1-E-128 | pass | 7.23× | target |
| Mito-1-E-256 | pass | 8.20× | target |
| Mito-1-E-512 | pass | 8.46× | target |
| Mito-2-E-128 | pass | 7.75× | target |
| Mito-2-E-256 | pass | 8.22× | target |
| Mito-2-E-512 | pass | 9.36× | target |

## 第二轮：接入共享硬件 SM3（增量收益）

本候选原先的热点（GF(2^m)/gf2x 等）已由第一轮修复，但其自带软件 SM3 压缩 `sm3_bit_compress` 仍在辅助哈希路径上。本轮把它换成仓库已验证的 **K3 硬件 SM3 内核** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（zvksh `vsm3c.vi`/`vsm3me.vv` 草案编码）。兼容性逐项核对：同 IV、同变体常量（`0x79cc4519`/`0x7a879d8a`）、同大端装载、同 `dgst[i] ^= A..H` 链式、同签名，故**只替换压缩函数体**，其余逐字保留。

**增量**（本轮累计 ÷ 第一轮已发布）：

| 参数 | 第一轮 | 本轮累计 | 增量 | KAT |
|---|---:|---:|---:|---|
| Mito-1-128 | 4.83× | 5.10× | 1.055× | pass |
| Mito-1-256 | 5.74× | 6.03× | 1.051× | pass |
| Mito-1-512 | 8.06× | 8.20× | 1.018× | pass |
| Mito-1-E-128 | 4.74× | 4.99× | 1.052× | pass |
| Mito-1-E-256 | 6.39× | 6.67× | 1.044× | pass |
| Mito-1-E-512 | 7.49× | 7.63× | 1.018× | pass |
| Mito-2-E-128 | 5.29× | 5.63× | 1.064× | pass |
| Mito-2-E-256 | 6.66× | 6.94× | 1.042× | pass |
| Mito-2-E-512 | 8.42× | 8.68× | 1.032× | pass |

确认运行 `--qualify --samples 10 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT 通过。累计值已同步到本文档顶部结果表与 CSV；**增量才是本轮的新增收益**，累计值包含第一轮成果。

## 第三轮：DRNG 中的第二份 SM3（增量收益）

第二轮只替换了 `auxfunc.c`。本候选在 `drng.c` 里还有**一份契约完全相同的 `sm3_bit_compress`**，而其 DRNG 被真实 API（不只是 KAT 生成器）调用，因此第二轮的测量低估了 SM3 的占比。本轮把 `drng.c` 的压缩体一并换成同一个共享硬件内核，兼容性核对项与第二轮完全一致（同 IV、同变体常量、同大端装载、同链式、同签名），其余逐字保留。

**增量**（本轮累计 ÷ 第二轮已发布）：

| 参数 | 第二轮 | 本轮累计 | 增量 | KAT |
|---|---:|---:|---:|---|
| Mito-1-128 | 5.10× | 7.27× | 1.425× | pass |
| Mito-1-256 | 6.03× | 7.24× | 1.200× | pass |
| Mito-1-512 | 8.20× | 9.02× | 1.101× | pass |
| Mito-1-E-128 | 4.99× | 7.23× | 1.448× | pass |
| Mito-1-E-256 | 6.67× | 8.20× | 1.230× | pass |
| Mito-1-E-512 | 7.63× | 8.46× | 1.109× | pass |
| Mito-2-E-128 | 5.63× | 7.75× | 1.376× | pass |
| Mito-2-E-256 | 6.94× | 8.22× | 1.184× | pass |
| Mito-2-E-512 | 8.68× | 9.36× | 1.078× | pass |
确认运行 `--qualify --batches 3 --workers 1 --cpu 2`，AB/BA 交替，每侧 30 个样本，完整 KAT 通过。累计值已同步到本文档顶部结果表与 CSV；**增量才是本轮的新增收益**。

## 组件与结论

- Mito 为基于 GF(2)[x]/(x^n−1) 环乘的码基 KEM。参考 `gf2x.c` 的 Karatsuba 基例 `schoolbook_mul` 为逐比特移位/掩码异或（每字 64 比特 × n 字），是环乘热点。
- **zvbc 无进位乘**（`asm/gf2.S → _shared/gf2/clmul.S`）：`schoolbook_mul` 改为 `pqf_clmul_acc(c+i+j, a[i], b[j])`（vclmul/vclmulh 一次完成 64×64→128 GF(2)[x] 乘积并异或累加），内层运算量降 64×；Karatsuba 阈值由 16 降至 8 以减少递归。9 参数共用同一 `gf2x.c`（逐位一致），单胶水覆盖。
- PARAM_N 越大（512 级 n≈10⁵）环乘占比越高，收益越大（8.4×）。
- 差分：4 个代表参数（VN=161/241/1021/1661）× 60 次随机/稀疏输入 `vect_mul_1` 逐位一致。
