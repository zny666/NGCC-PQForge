# TriQ-KEM（kem-37）RVA23 优化证据（最终确认）

[English](<RESULT-en.md>)

- **决定**：PROMOTE（4/4 参数 target：TriQ-KEM-128 = 4.12×、256 = 5.84×、384 = 6.20×、512 = 6.38×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-37/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：162 成员、2.1MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/triq-1/`，板卡 k3-p213 `~/pqf-rva23-archive/triq-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| TriQ-KEM-128 | pass | 4.12× | target |
| TriQ-KEM-256 | pass | 5.84× | target |
| TriQ-KEM-384 | pass | 6.20× | target |
| TriQ-KEM-512 | pass | 6.38× | target |

## 组件与结论

- **GF(2)[x] 多项式乘法**：参考递归 Karatsuba（阈值 8 字）+ 位串行 schoolbook 基例（每字 64 位移位-XOR）。仅将 schoolbook 替换为 zvbc 无进位乘累加 `pqf_clmul_acc`（`vclmul.vv`/`vclmulh.vv`，共享 `_shared/gf2/clmul.S`），基例运算量降 64×；Karatsuba 递归与模约简逐字保留。
- 加速比低于 gf2 域乘候选（BRA/kem-10）因参考已用 Karatsuba 摊薄了 schoolbook 占比，但仍稳定达标。
- 差分：4 参数 × 40 次随机全字多项式 vect_mul 逐位一致（VEC_N_SIZE_64 = 255/787/1526/2463）。
