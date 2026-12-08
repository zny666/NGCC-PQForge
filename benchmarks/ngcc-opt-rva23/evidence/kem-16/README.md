# HARE（kem-16）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（4/4 参数达标：HARE-128-kr = 3.46× pass、256-kr = 3.66×、384-kr = 5.32×、512-kr = 4.97× target，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-16/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：162 成员、2.2MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/hare-1/`，板卡 k3-p213 `~/pqf-rva23-archive/hare-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| HARE-128-kr | pass | 3.46× | pass |
| HARE-256-kr | pass | 3.66× | target |
| HARE-384-kr | pass | 5.32× | target |
| HARE-512-kr | pass | 4.97× | target |

## 组件与结论

- **GF(2)[x] 多项式乘法**：共享 hare_core/ref/gf2x.c，位串行 schoolbook 基例（阈值 16 字）→ zvbc 无进位乘累加 `pqf_clmul_acc`（共享 `_shared/gf2/clmul.S`）；Karatsuba 递归与模约简逐字保留。
- 差分：4 参数 × 40 次随机全字多项式 vect_mul 逐位一致（VEC_N_SIZE_64 = 327/819/1639/2719）。
