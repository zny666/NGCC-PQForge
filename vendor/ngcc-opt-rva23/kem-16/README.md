# kem-16 HARE — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。共享 hare_core/ref/gf2x.c：位串行 schoolbook 基例（阈值 16）→ zvbc clmul 累加（`asm/gf2.S` → `_shared/gf2/clmul.S`），Karatsuba 递归保留。

## 验证
4 参数 × 40 次 vect_mul 差分逐位一致；完整 KAT + 30×3 确认 3.46×/3.66×/5.32×/4.97×（达标）。
