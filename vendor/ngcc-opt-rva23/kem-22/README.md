# kem-22 Mithril — RVA23（K3 实测）向量化 Toom-4 基例 + 硬件 SM3

[English](README-en.md)

后端身份 `RVA23_Assembly`。Mithril 为 Ring-LWR KEM（N=128，u16 mod 2^13），环乘 Toom-4，哈希 NGCC SM3。3 参数。

## 内核
- `asm/poly32.S` `pqf_mithril_mul32(a,b,out[64])`：RVV e16 m2 `vmul.vx` 32×32→64 竖式乘（out 预清零），替代参考 `karatsuba32_simple_u16`（~576 标量乘）基例。
- `asm/sm3.S → _shared/sm3/hw_compress.S`：硬件 SM3 压缩。

## 胶水
`poly_rvv.c`（arith/poly.c：karatsuba32 基例 → mul32）、`auxfunc_rvv.c`（sm3_bit_compress → 硬件）。Toom-4 折叠/插值保留 C。

## 验证
完整 KAT + 30×3 确认 3/3 pass 3.08–3.16×。
