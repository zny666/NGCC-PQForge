# Galas（sign-12）RVA23 优化证据（最终确认）

- **决定**：PROMOTE（4/8 参数 target：F 变体 160F 3.96×、256F 5.23×、384F 5.81×、512F 6.86×；S 变体 160S 1.97×、256S 1.69×、384S 2.13×、512S 2.50× pass，诚实归档 below_target；完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/sign-12/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核，Bianbu gcc 15.2.0。RVA23U64 子集（含 zvbc）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（sha256 逐一核对）。
- **确认运行**：`--qualify --samples 5 --batches 3 --workers 1 --cpu 2`（512 参数极慢 ~90s/样本，按慢算法约定缩减样本），AB/BA 交替，完整 KAT。
- **归档**：sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/galas-1/`，板卡 `~/pqf-rva23-archive/galas-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Galas-160F | pass | 3.96× | target |
| Galas-160S | pass | 1.97× | below_target |
| Galas-256F | pass | 5.23× | target |
| Galas-256S | pass | 1.69× | below_target |
| Galas-384F | pass | 5.81× | target |
| Galas-384S | pass | 2.13× | below_target |
| Galas-512F | pass | 6.86× | target |
| Galas-512S | pass | 2.50× | pass |

## 组件与结论

- Galas 为 GF(2^n) 上签名方案，核心为域乘 gf_mul（参考逐比特 shift-and-XOR）+ 宽积归约 gf_reduce_wide（参考逐比特折叠）。
- **域乘 zvbc clmul**（`gf2n_rvv.c` + `asm/gf2.S` → `_shared/gf2/clmul.S` `pqf_clmul_acc`）：逐比特串行乘（64× 运算）替换为 `vclmul/vclmulh` 无进位乘累加，schoolbook 按字展开。
- **归约折叠 clmul 化**：域乘 clmul 化后剖面显示 `gf_reduce_wide`（逐比特）成为 **76%** 瓶颈。Galas 不可约多项式低次（n=128:0x87, 160:0x2d, 256:0x425, 384:0x18041, 512:0x125），p_low 次数 ≤16，折叠 2 次即收敛；用 clmul_acc 计算 hi×p_low 替代逐比特归约。
- F 变体（域乘/归约占比高）收益最大（512F 6.86× target）；S 变体其他组件占比相对更高，端到端 1.7–2.1×（below_target，诚实归档）。
- 差分：gf2n 域乘/归约对随机输入逐位一致；完整 KAT 通过（8 参数）。
