# kem-37 TriQ-KEM — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。TriQ 热点为 GF(2)[x] 多项式乘法（mod X^n-1），参考用递归 Karatsuba + 位串行 schoolbook 基例。

## 内核
- `gf2x_rvv.c`：参考 gf2x.c 逐字保留（Karatsuba 递归、模约简、vect_mul ABI），仅将位串行 `schoolbook_mul`（每字 64 位移位-XOR）替换为 zvbc 无进位乘累加 `pqf_clmul_acc`（`vclmul.vv`/`vclmulh.vv`，共享 `_shared/gf2/clmul.S`）。基例运算量降 64×。
- `asm/gf2.S` → `_shared/gf2/clmul.S`。

## 验证
4 参数 × 40 次随机全字多项式 vect_mul 差分逐位一致；完整 KAT + 30×3 确认见证据目录。
