# kem-18 Loong — RVA23（K3 实测）向量化竖式环乘 + 硬件 SM3

[English](README-en.md)

后端身份 `RVA23_Assembly`。Loong 为模 Q=8191（2^13−1）格 KEM（N=12/16/20/24），环乘 negacyclic 矩阵 + 竖式 poly_mul，哈希 NGCC SM3。4 参数，poly.c/auxfunc.c 共用。

## 内核
- `asm/poly.S` `pqf_loong_mulacc(t,a,b,n)`：RVV `vwmul.vx`（e16→e32 宽化符号乘）条带化竖式累加 t[i+j] += a[i]·b[j]（t 预清零）。折叠 + standard_mod（梅森归约）保留 C。
- `asm/sm3.S → _shared/sm3/hw_compress.S`：硬件 SM3 压缩。

## 胶水
`poly_rvv.c`（poly_mul 竖式 → mulacc）、`auxfunc_rvv.c`/`drng_rvv.c`（硬件 SM3）。

## K3 注意
宽化乘 vwmul.vx 结果 e32 m2，需 vsetvli 切换 e16↔e32 做累加；int16 操作数用 lh 符号载入。

## 验证
完整 KAT + 30×3 确认 3/4 pass（256/384/512 2.60–2.93×；128 2.40× below_target）。

## 复核更新（向量化梅森归约）
pcprof 剖面证实 Loong128 SM3 占 ~38%（已硬件化，修正「SM3 占比低」推断）、矩阵/竖式 ~46%。新增 `asm/fold.S` `pqf_loong_fold`：negacyclic 折叠的分支化梅森归约（mod 8191）改 e32 无分支向量（vmax 绝对值 + 掩码条件减 + vrsub 符号修正 + vnclip 窄化）。结果：4/4 pass（128 2.40×→2.61×）。
