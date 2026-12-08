# kem-23 Mito — RVA23（K3 实测）zvbc 无进位乘环乘优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。Mito 为 GF(2)[x]/(x^n−1) 环乘码基 KEM，9 参数（Mito-1/1-E/2-E × 128/256/512）共用同一 `gf2x.c`。

## 内核（asm/gf2.S → _shared/gf2/clmul.S）
`pqf_clmul_acc(r,a,b)`：zvbc `vclmul.vv`/`vclmulh.vv` 一次完成 64×64→128 GF(2)[x] 乘积，lo/hi 异或累加到 r[0]/r[1]。

## 胶水（gf2x_rvv.c）
参考 `gf2x.c` 的 Karatsuba 基例 `schoolbook_mul`（逐比特移位/掩码异或）改为双重循环 `pqf_clmul_acc(c+i+j,a[i],b[j])`，内层运算量降 64×；Karatsuba 阈值 16→8 减少递归。reduce/vect_mul_1/2/4 保持不变。

## 验证
4 代表参数（VN=161/241/1021/1661）× 60 次差分逐位一致；完整 KAT + 30×3 确认 9/9 target 4.74–8.40×。
