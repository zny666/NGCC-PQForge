# kem-04 BAG-Piglet — RVA23（K3 实测）RVV 优化

后端身份 `RVA23_Assembly`。位串行 GF(2^m) 域乘/字节查表平方 → zvbc clmul 累加（`asm/gf2.S` → `_shared/gf2/clmul.S`）。m=47/79/103/131。reduce/求逆/ABI 保留参考。

## 验证
4 域 × 500 × 3 运算 = 6000 次差分逐位一致；完整 KAT + 30×3 确认 2.08×/2.86×/2.55×/2.51×（3/4 达标，128 below_target）。
