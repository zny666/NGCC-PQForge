# kem-36 TRIKE — RVA23（K3 实测）zvbc 向量化环乘 + 解码器优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。TRIKE 为 GF(2)[x]/(x^r−1) 环乘码基 KEM，4 参数（TRIKE-2/5/7/9，r=15581/32987/62981/103043）。各参数 `gf2x.c`/`decoder.c` 风格不同，按参数分派胶水。

## 内核（asm/gf2.S）
- `pqf_gf2x_schoolbook(r,a,b,n)`：**向量化 GF(2)[x] 竖式乘法**。对每个 i，以 `vclmul.vx`/`vclmulh.vx`（zvbc）一次处理一个 e64 m2 chunk 的 b（而非逐乘积调用），lo/hi 分别异或累加到 r[i+j]、r[i+j+1]。相比逐乘积 `pqf_clmul_acc`（每次调用含 vsetvli+标量搬运），大幅降低每乘积开销。
- 共享 `pqf_clmul_acc`（_shared/gf2/clmul.S）一并编入。

## 胶水
- `gf2x_rvv_{2,5,7,9}.c`：Karatsuba 基例 schoolbook → `pqf_gf2x_schoolbook`；阈值 n64≤1 → ≤8（参考阈值 1 时 3^log2(n) 个叶子，递归开销大）。`gf2x_mul` 去除每次调用的 aligned_alloc/trike_alloc + 全缓冲 preclear（Karatsuba 先写后读，基例已 memset 输出），改栈数组；TRIKE-5/7/9 逐字节↔字转换改 memcpy（LE 位等价），仅清零 R_SIZE_BYTES 之后填充字节（含末字高位，避免未初始化栈）。
- `decoder_rvv_{2,5}.c`：calc_upc_block 的 `(i+idx[k])%PARAM_R` 改无分支条件减（i,idx[k]<r）。

## 结果与限制
keygen（gf2x_inv 环乘主导）~9×、encaps ~3×；**decaps 由比特翻转解码器 calc_upc_block（稀疏校验位 gather+计数）主导**，该位级 gather 在 K3 难以高效向量化（索引 gather 慢），故端到端：TRIKE-2 1.58× below_target，TRIKE-5/7/9 随 r 增大环乘占比升高而达标。如实记录解码器限制。

## 验证
4 参数 × 40 次 gf2x 差分（含栈毒化）逐位一致；完整 KAT + 30×3 确认。
