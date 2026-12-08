# TriQ-KEX（kex-09）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（4/4 参数 target：TriQ-KEX-128 = 3.82×、256 = 5.54×、384 = 4.67×、512 = 6.27×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kex-09/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：162 成员、8.5MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/triq-kex-1/`，板卡 k3-p213 `~/pqf-rva23-archive/triq-kex-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| TriQ-KEX-128 | pass | 3.82× | target |
| TriQ-KEX-256 | pass | 5.54× | target |
| TriQ-KEX-384 | pass | 4.67× | target |
| TriQ-KEX-512 | pass | 6.27× | target |

## 组件与结论

- **GF(2)[x] 多项式乘法**：与 TriQ-KEM 同源 gf2x.c（逐字相同）。位串行 schoolbook 基例（阈值 8 字）→ zvbc 无进位乘累加 `pqf_clmul_acc`（共享 `_shared/gf2/clmul.S`）；Karatsuba 递归与模约简逐字保留。
- 差分：4 参数 × 40 次随机全字多项式 vect_mul 逐位一致。
