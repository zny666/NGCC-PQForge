# TRIKE（kem-36）RVA23 优化证据（最终确认 · 位平面解码器）

- **决定**：PROMOTE（4/4 参数 target：TRIKE-2/5/7/9 端到端 14.9–21.6×，完整 KAT 通过）。较上一版（仅 gf2x clmul，1/4 达标 2.93×）大幅提升。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-36/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu6 绑核，Bianbu gcc 15.2.0。RVA23U64 子集（含 zvbc）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（sha256 核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 6`，AB/BA 交替，完整 KAT。
- **归档**：sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/trike-2/`，板卡 `~/pqf-rva23-archive/trike-2/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| TRIKE-2 | pass | 15.35× | target |
| TRIKE-5 | pass | 16.01× | target |
| TRIKE-7 | pass | 19.04× | target |
| TRIKE-9 | pass | 21.04× | target |

## 组件与结论（参考 AArch64 实现交叉移植）

- TRIKE 为 GF(2)[x] 上 QC-MDPC 码 KEM。上一版仅把 gf2x 环乘 clmul 化（keygen ~9×），但 **decaps 比特翻转解码器**仍是参考的逐位 `calc_upc_block`：对 R 个位置各扫描 D 个稀疏列索引提取 1 比特（O(R·D) 位 gather），主导 decaps 耗时（此前 RESULT 已列为"剩余优化点未落地"）。
- **参考 aarch64 `kem-36/glue/decoder_opt.c` 的位平面并行计数器算法**（平台中立 C 重构）：UPC 计数 = syndrome 的 D 个循环旋转之和。不再逐位求计数，而是把 D 个旋转累加为 **8 个位平面的 ripple-carry 计数器**（64 位字宽），再用**平面借位减法**直接产生翻转掩码（count≥threshold）。
- **RVV 落地**（`asm/decoder.S`）：
  - `pqf_upc_rot`：单旋转的平面累加。预构建 sp2（syndrome 双周期 2n 字缓冲，使每个旋转的窗口为无回绕 funnel 移位），e64 m4（16 字/迭代）宽 `vsrl.vx/vsll.vx/vor` 算窗口，8 平面 `vxor`（和位）+`vand`（进位）ripple-carry。宽位运算正是 K3 向量强项（无 gather、无 vtype 切换）。
  - `pqf_flip`：平面阈值。e64 m4 宽 `vor/vand/vxor` 借位递推 borrow=(~ai&(bi|borrow))|(bi&borrow)，ge=~borrow 异或入 e。
  - C 侧（`decoder_planes_5.c`/`decoder_planes_2.c`）：整数定点 threshold（非 T2）/ double threshold（T2），sp2 构建，Hamming 权重 popcount。
- 复杂度由 O(R·D) 位提取降为 O(D·n·8) 字宽位运算（n=R/64，约 64× 更少运算）且向量化。TRIKE-2/5/7/9 由 1.58/2.93/1.33/1.94× 提升至 14.9–21.6×（target），与 aarch64（7.4–21.1×）相当或更优。
- 完整 KAT 通过（4 参数）；gf2x clmul 环乘保留。
