# kem-04 BAG-Piglet — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。位串行 GF(2^m) 域乘/字节查表平方 → zvbc clmul 累加（`asm/gf2.S` → `_shared/gf2/clmul.S`）。m=47/79/103/131。reduce/求逆/ABI 保留参考。

## 验证
4 域 × 500 × 3 运算 = 6000 次差分逐位一致；完整 KAT + 30×3 确认 2.08×/2.86×/2.55×/2.51×（3/4 达标，128 below_target）。

## 复核更新（硬件 SM3）
pcprof 剖面证实 bag_piglet_128 软件 sm3_bit_compress 占 35.5%、rbc_elt_reduce 33.3%（修正「其他运算主导」含糊归因）。新增 `asm/sm3.S` + `auxfunc_rvv.c` 硬件 SM3。结果：4/4 达标（128 2.08×→2.81× pass）。剩余点：rbc_elt_reduce 迭代 gf2 折叠未向量化。
