# VDOO（sign-33）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-33/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

VDOO 是多元二次签名，keygen 占整个流程的 73%（vdoo_128）到 98%（vdoo_256/512）。热点是 GF(256)=GF(16)[X]/(X²+X+xy) 塔域上的矩阵乘加：参考实现每个元素走一次 `gf256_mul` Karatsuba 标量电路（约 100 条指令），且带秘密相关分支。

- **RVV 位切片塔域内核**（[vdoo_rvv.h](../../../../vendor/ngcc-opt-rva23/sign-33/vdoo_rvv.h)）：把 GF4/GF16/GF256 的掩码/移位/AND/XOR 电路向量化，重定义 `gf16v_madd`、`gf256v_madd`、`gf256v_add`。不做查表——K3 的 `vrgather` 要几十周期，而整张线性映射只要二十几条 ALU 指令，同时消掉了秘密索引访存。
- **SEW=8 + LMUL=4**：电路是逐位的、掩码后移位不跨字节，所以 e8 与 e32 每迭代处理的字节数相同（VLEN=256 下 128 字节），但 e8 省掉每次调用的对齐判断、字数移位和残字尾部。实测 e8 更快（vdoo_128 13.0 ms/流程 vs e32 的 15.8）。LMUL 1/2/4 中 4 最快。
- **keygen 的 S 变换分块**（[rvv_vdoo_keypair.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_vdoo_keypair.c)）：参考 `apply_S_to_FT` 是 monomials×rows×cols 三重标量循环（vdoo_128 4600 万次、vdoo_256 4.07 亿次、vdoo_512 38 亿次乘法）。把一批 monomial 转置成 `panel[col][j]` 后，每个 (row,col) 变成一次覆盖整批的向量 madd。
- **共享硬件 SM3**：auxfunc.c 与 drng.c 的 `sm3_bit_compress` 换成 [_shared/sm3/hw_compress.S](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（zvksh，K3 可执行的 draft 编码）。
- 三个参数的 `parallel_matrix_op.c`、`blas_comm.c`、`auxfunc.c`、`drng.c`、`vdoo_keypair.c` 逐字节相同，一份胶水经 `default.replace` 覆盖全部；此前只采用 vdoo_256。

汇编入口：[asm/gf256.S](../../../../vendor/ngcc-opt-rva23/sign-33/asm/gf256.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-33/asm/sm3.S)。配置声明的 ISA 要求：`v`、`zvksh`。

### 实测排除的尝试

- **sign 路径的 `substitute_fixed_vars` 向量化**：把 j 维连续提取成 panel 再做向量 madd，反而更慢（vdoo_128 15.7 ms vs 10.5 ms）。参考的 `if (c != 0)` 跳过了大量零系数，F 是稀疏的；稠密向量做的功比稀疏标量多。已回退。
- **按 row 而非 monomial 向量化 S 变换**：S 本来就按 row 连续，无需转置，但每批只有 M=70/95/195 行，不如 128 个 monomial 宽，实测 1.86×/2.31× 低于分块版的 1.95×/2.40×。已回退。
- 秘密索引查表（`vrgather` 或标量表）会破坏常数时间，未采用。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| vdoo_128<br>vdoo_256<br>vdoo_512 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-33/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-rva23/sign-33/glue/drng.c)<br>[rvv_blas_comm.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_blas_comm.c)<br>[rvv_parallel_matrix_op.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_parallel_matrix_op.c)<br>[rvv_vdoo_keypair.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_vdoo_keypair.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| vdoo_128 | 1.95× | 30 |
| vdoo_256 | 2.40× | 30 |
| vdoo_512 | 2.49× | 30 |
确认运行：`--qualify --samples 10 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验。**样本数取 10×3 而非 30×3**：vdoo_512 参考单次流程约 104 s，30×3 双侧需数小时板机时间；N 逐参数如实记录在 CSV。

分量收益：keygen 2.83×/2.45×/2.57×，sign 1.08×/1.01×/1.01×，verify 1.00×。keygen 占流程绝大部分，sign/verify 不含被替换的 madd 路径，因此端到端收益由 keygen 决定；vdoo_128/256 如实记为 below_target，vdoo_512 为 pass。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
