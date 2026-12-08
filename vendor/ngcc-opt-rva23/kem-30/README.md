# kem-30 PolarLAC — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。实测平台 SpacemiT K3（VLEN=256，RVA23U64 子集）。
基线为 `benchmarks/data/rva23/performance.json` 冻结的 K3 参考模块。

## 内核（asm/gen_ntt.py → asm/ntt.S，勿手改）

| 内核 | 内容 | 适用参数 |
|---|---|---|
| `pqf_pl_ntt/intt_{N}_{q}` | 不完整 NTT/invNTT（N=256 到 len2，N=512 到 len4，N=1024 到 len8），SEW16 Montgomery 借位技巧（vmul/vmulh+QINV+无符号借位掩码，mu 策略），int16 回绕加减与参考逐位一致（q=257 时 2^16≡1 mod q；q=769 依赖参考同样的回绕语义）；len≤8 层跨块 vlse16/vsse16 向量化 | 全部 5 参数 × q∈{257,769} |
| `pqf_pl_pw_{256}_{q}` | 2×2 base_mul 点积：vlseg2/vsseg2 对拆分，5 Montgomery/对，交错 ±zeta 表 | POLARLAC-128/Light |
| `pqf_pl_pw4_{512}_{q}` | 4×4 Karatsuba base_mul：13 Montgomery/块，16 块/迭代 stride 8B | POLARLAC-256 |
| `pqf_pl_pw8_{1024}_{q}` | 8×8 Karatsuba base_mul：43 Montgomery/块，b/c 转置 spills 到栈，a0-a4 寄存器在最后一次使用后回收为 k0-k4 累加器（按 i 分组配对序保证生存期） | POLARLAC-512/512-Star |
| `pqf_pl_adj/adj4/adj8` | 共轭伴随：输出块号 = N/块宽-1-输入块号（精确反序），块内 (a0, fqmul(a_{w-1},z), …, fqmul(a1,z))；vrgather  lane 反序（vd≠vs2） | 全部 |
| `asm/sm3.S` | 共享硬件 SM3 压缩（OpenSSL 提取草案编码，`_shared/sm3/hw_compress.S`） | 全部 |
| `asm/polar.S` | SC 译码 LLR 内核：`pqf_pl_polar_f`（min-sum，(a^b)>>63 符号掩码 + vmax 绝对值 + 条件取负）、`pqf_pl_polar_g`（(1-2u)a+b，u 位 vlse8+vzext.vf8，g 需 VLEN≥256）；e64 vsetvli 循环 | 全部 |

胶水 `polar_rvv.c`：重命名 include 参考 polar.c 获取参数专属表（lambda_offset/llr_layer_vec/bit_layer_vec/node_type_matrix/psi_vec/data_pos_sorted/polar 控制块）；R1_SC_arr/decode_polar 逐字保留，仅 f/g beta 循环替换为内核调用（9 处）；encode_polar_opt 保留公共名（poly.c 外部调用）。五个参数的译码函数体经 diff 确认完全一致。
胶水 `ntt_rvv.c`：重命名 include 参考 ntt.c 获取私有 zeta 表；Star（RL_KEM_Q==769）con 变换用 f/fn 表（无 con_ntt_* 表）；±zeta 交错表 128 项幂等懒初始化。
`auxfunc_rvv.c`/`drng_rvv.c`：SM3 包装字访问特化（bswap32 输出/长度字、去除冗余 memset），与参考逐位一致（含参考长度字 `(block_num>>32)<<9` 的精确语义）。

## 不采用

FFT combine/bound RVV 内核（`_shared/fft/`）差分逐位一致但实测 0.62×：
ci16_mul_tw 3 个独立乘法标量 ILP 高 + 递归调用开销，K3 宽标量核占优（见 docs quirks 10）。

## 验证

- 差分：5 参数 × 1600 次随机全 int16 域试验（NTT/intt/点积/伴随/拒绝分数）全部逐位一致；
  SM3 包装 900 次（sm3hash/pseudohash/pseudoXOF，含非字节对齐位长）一致；
  polar 译码 5 参数 × 400 次 × 2 函数（decode_polar/R1_SC_arr，含全 int64 域/零值/有界 LLR）一致。
- 每参数完整 KAT + 30×3 配对测量见 `benchmarks/ngcc-opt-rva23/evidence/kem-30/`。
