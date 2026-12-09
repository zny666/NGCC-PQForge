# TriQ-KEM（kem-37）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（4/4 参数 target：TriQ-KEM-128 = 4.12×、256 = 5.84×、384 = 6.20×、512 = 6.38×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-37/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：162 成员、2.1MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/triq-1/`，板卡 k3-p213 `~/pqf-rva23-archive/triq-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| TriQ-KEM-128 | pass | 5.21× | target |
| TriQ-KEM-256 | pass | 6.70× | target |
| TriQ-KEM-384 | pass | 6.79× | target |
| TriQ-KEM-512 | pass | 7.44× | target |

## 第二轮：接入共享硬件 SM3（增量收益）

本候选原先的热点（GF(2^m)/gf2x 等）已由第一轮修复，但其自带软件 SM3 压缩 `sm3_bit_compress` 仍在辅助哈希路径上。本轮把它换成仓库已验证的 **K3 硬件 SM3 内核** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（zvksh `vsm3c.vi`/`vsm3me.vv` 草案编码）。兼容性逐项核对：同 IV、同变体常量（`0x79cc4519`/`0x7a879d8a`）、同大端装载、同 `dgst[i] ^= A..H` 链式、同签名，故**只替换压缩函数体**，其余逐字保留。

**增量**（本轮累计 ÷ 第一轮已发布）：

| 参数 | 第一轮 | 本轮累计 | 增量 | KAT |
|---|---:|---:|---:|---|
| TriQ-KEM-128 | 4.11× | 5.21× | 1.266× | pass |
| TriQ-KEM-256 | 5.82× | 6.70× | 1.151× | pass |
| TriQ-KEM-384 | 6.20× | 6.79× | 1.095× | pass |
| TriQ-KEM-512 | 6.51× | 7.44× | 1.143× | pass |

确认运行 `--qualify --samples 10 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT 通过。累计值已同步到本文档顶部结果表与 CSV；**增量才是本轮的新增收益**，累计值包含第一轮成果。

## 组件与结论

- **GF(2)[x] 多项式乘法**：参考递归 Karatsuba（阈值 8 字）+ 位串行 schoolbook 基例（每字 64 位移位-XOR）。仅将 schoolbook 替换为 zvbc 无进位乘累加 `pqf_clmul_acc`（`vclmul.vv`/`vclmulh.vv`，共享 `_shared/gf2/clmul.S`），基例运算量降 64×；Karatsuba 递归与模约简逐字保留。
- 加速比低于 gf2 域乘候选（BRA/kem-10）因参考已用 Karatsuba 摊薄了 schoolbook 占比，但仍稳定达标。
- 差分：4 参数 × 40 次随机全字多项式 vect_mul 逐位一致（VEC_N_SIZE_64 = 255/787/1526/2463）。
