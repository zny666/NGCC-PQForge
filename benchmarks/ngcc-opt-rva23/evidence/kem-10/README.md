# C-Multi-UR-AG（kem-10）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（3/3 参数 target：CMultiURAG-128 = 38.6×、CMultiURAG-256 = 55.7×、CMultiURAG-512 = 21.1×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-10/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：145 成员、2.2MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/urag-1/`，板卡 k3-p212 `~/pqf-rva23-archive/urag-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| CMultiURAG-128 | pass | 38.6× | target |
| CMultiURAG-256 | pass | 55.7× | target |
| CMultiURAG-512 | pass | 21.1× | target |

## 组件与结论

- **GF(2^m) 域乘法**：参考位串行 `rbc_elt_ur_mul`（每次重建 64 项移位表，79/127/181 轮）→ zvbc 硬件无进位乘 `pqf_clmul_acc`（共享 `_shared/gf2/clmul.S`）。m=79/127/181（limb 2/2/3）。
- q-多项式运算（qpoly）与矩阵（rbc_mat）建立在域乘法之上，随域乘法加速自动获益，无需单独优化。
- reduce/求逆调度/nth_root/采样/序列化 ABI 逐字保留参考。
- 差分：3 域 × 500 次 × 5 运算共 7500 次逐位一致。
