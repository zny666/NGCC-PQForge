# kex-09 TriQ-KEX — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。与 TriQ-KEM 同源 gf2x.c：位串行 schoolbook 基例 → zvbc clmul 累加（`asm/gf2.S` → `_shared/gf2/clmul.S`），Karatsuba 递归保留。

## 验证
4 参数 × 40 次 vect_mul 差分逐位一致；完整 KAT + 30×3 确认 3.82×/5.54×/4.67×/6.27×（target）。
