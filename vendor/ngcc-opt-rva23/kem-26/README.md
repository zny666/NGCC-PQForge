# kem-26 NSS-HQC — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。HQC 是码基 KEM，两大热点：环乘法（GF(2)[x]/(x^N-1)）与 Reed-Muller 译码。

## 内核

| 文件 | 内容 |
|---|---|
| `nss_hqc_core_rvv.c` + `asm/ring.S` | 参考 `ring_mul_by_sparse` 逐 (i,j) 位对 O(N²) 位运算 → 改为对 sparse 每个置位 XOR  dense 的一次循环旋转（同一卷积，O(weight·N/64) 字运算）。`pqf_ring_rot_xor`（RVV e64 漏斗移位 (ext>>sh)\|(ext_next<<(64-sh))，sh==0 单独路径因 RVV 移位按 log2(SEW) 掩码）。 |
| `code_layer_rvv.c` + `asm/fht.S` | 参考 `rm_decode_symbol` 对 256 符号 ×128 点 ×MULT 重复 O(256·128·MULT) → 折叠 MULT 重复为 128 点软向量后快速 Walsh-Hadamard 变换（O(128·7)）一次得到全部 256 个 RM(1,7) 符号相关。`pqf_fht128`（len=1,2,4 标量蝶形，len=8,16,32,64 RVV e32 vadd/vsub）。符号=(i<<1)\|(h[i]<0)，平局取最低符号与参考严格 > 一致。 |

nss_hqc_core.c / code_layer.c 跨 4 参数逐字相同（常数来自 params.h，N=29443/54493/122579/217901）。

## 验证

- 环乘法差分：60 次（sparse 权重 66/100/全随机）逐位一致。
- RM 译码差分：2000 次随机码字（符号 + 可靠度）逐位一致。
- 完整 KAT + 30×3 配对确认见证据目录。
