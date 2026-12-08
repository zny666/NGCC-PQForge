# kem-24 MORNING-Scabbard — RVA23（K3 实测）向量化 Toom-Cook 基例 + 硬件 SM3

[English](README-en.md)

后端身份 `RVA23_Assembly`。Scabbard 为 Kyber 类 KEM（SCABBARD_N=64/128/256），环乘 Toom-Cook（9 个 N_SM_16×N_SM_16 u16 竖式积），哈希 NGCC SM3。3 参数。

## 内核
- `asm/poly16.S` `pqf_scabbard_mul16(acc,a,b,n)`：RVV e16 m4（VLMAX 64）`vmul.vx` 条带化 NxN 竖式乘加，n=N_SM_16=16/32/64。替代 `poly_TC_pointwise_acc` 内层 9 个竖式积。
- `asm/sm3.S`：硬件 SM3 压缩。

## 胶水
`poly_rvv_<param>.c`（各参数 poly.c 仅替换 pointwise_acc → 9×mul16）、`auxfunc_rvv.c`/`drng_rvv.c`（硬件 SM3）。各参数 poly.c 其余函数不同，按参数分派。

## K3 注意
e16 m4 VLMAX=64 单 chunk 覆盖 n≤64；vsetvli 立即数 ≤31 用 li+vsetvli。

## 验证
完整 KAT + 30×3 确认 3/3 target 3.30×/5.02×/8.45×。
