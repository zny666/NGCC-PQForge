# BRA（kem-06）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（3/3 参数 target：BRA-128 = 33.4×、BRA-256 = 42.8×、BRA-512 = 62.0×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-06/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：145 成员、0.88MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/bra-1/`，板卡 k3-p213 `~/pqf-rva23-archive/bra-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| BRA-128 | pass | 34.08× | target |
| BRA-256 | pass | 44.57× | target |
| BRA-512 | pass | 63.44× | target |

## 第二轮：接入共享硬件 SM3（增量收益）

本候选原先的热点（GF(2^m)/gf2x 等）已由第一轮修复，但其自带软件 SM3 压缩 `sm3_bit_compress` 仍在辅助哈希路径上。本轮把它换成仓库已验证的 **K3 硬件 SM3 内核** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（zvksh `vsm3c.vi`/`vsm3me.vv` 草案编码）。兼容性逐项核对：同 IV、同变体常量（`0x79cc4519`/`0x7a879d8a`）、同大端装载、同 `dgst[i] ^= A..H` 链式、同签名，故**只替换压缩函数体**，其余逐字保留。

**增量**（本轮累计 ÷ 第一轮已发布）：

| 参数 | 第一轮 | 本轮累计 | 增量 | KAT |
|---|---:|---:|---:|---|
| BRA-128 | 33.46× | 34.08× | 1.018× | pass |
| BRA-256 | 42.66× | 44.57× | 1.045× | pass |
| BRA-512 | 61.91× | 63.44× | 1.025× | pass |

确认运行 `--qualify --samples 10 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT 通过。累计值已同步到本文档顶部结果表与 CSV；**增量才是本轮的新增收益**，累计值包含第一轮成果。

## 组件与结论

- **GF(2^m) 域乘法**：参考位串行移位-XOR `rbc_elt_ur_mul`/`ur_sqr` → zvbc 硬件无进位乘 `pqf_clmul_acc`（`vclmul.vv`/`vclmulh.vv`，共享 `_shared/gf2/clmul.S`）。m=67/83/127（均 2 limb）。
- reduce 稀疏模数折叠、求逆调度（M-2 步，现运行于快速乘法）、nth_root、采样/序列化 ABI 逐字保留参考。
- 差分：3 域 × 500 次 × 5 运算（mul/ur_mul/sqr/inv/reduce）共 7500 次逐位一致。
