# DKEX（kex-04）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-04/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- DKEX（Ding Key Exchange）基于 Dilithium/ML-DSA，perf 剖面（DKEX-128 参考）：montgomery_reduce 18.49%、KeccakF1600_StatePermute 12.85%、sm3_bit_compress 10.88%、invntt_tomont 7.36%、ntt 5.98%。
- **SM3 硬件化**（`asm/sm3.S` 共享 `pqf_sm3_hw_compress`，zvksh）：auxfunc.c 与 drng.c 的 sm3_bit_compress 桥接硬件 SM3（blocks≥1 守卫）。
- **收益受限原因**：SM3 仅占 ~11%，主热点为 Dilithium NTT（montgomery_reduce + ntt/invntt ~32%，串行 carry 链 K3 RVV 收益有限）与 Keccak-f[1600]（12.85%，每 lane 变量旋转 K3 不友好）。故仅 below_target。
- 完整 KAT 通过（3 参数）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kex-04/asm/sm3.S)。配置声明的 ISA 要求：`v`、`zvksh`。

## 第二轮：归约内联 + NTT/点乘向量化（推翻"RVV 收益有限"的旧结论）

第一轮只接硬件 SM3，端到端 0.82–1.0×，旧说明把原因归为"Dilithium NTT 串行 carry 链 K3 RVV 收益有限"。本轮证明该判断不成立：carry 链可以用**高低半积对**完全避开。

- **归约内联**（[reduce_inline.h](../../../../vendor/ngcc-opt-rva23/kex-04/reduce_inline.h)）：`reduce.h` 把 `montgomery_reduce`/`reduce32`/`caddq`/`freeze` 定义为命名空间化的**非内联导出函数**，DKEX-512 画像里 `montgomery_reduce` 单独占 19.6%（另 `DKE_montgomery_reduce` 2.7%），而 ntt/invntt/pointwise 本体合计仅 18%——很大一部分是调用开销。先包含 `dilithium/reduce.h` 让 include guard 生效，再重定义宏并拼入参考 `ntt.c`/`poly.c`/`polyvec.c`，函数体逐表达式照抄。
- **SEW=32 的九指令 Montgomery**（[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/ntt_rvv.c)）：`lo=low32(x*y)`、`hi=high32(x*y)`、`t=low32(lo*QINV)`，结果 `hi - high32(t*Q) - (lo <u low32(t*Q))`，与参考的 `(x*y - t*Q)>>32` 及 int32 截断逐位一致。**全程 e32，不进 64 位组、不切换 SEW、没有串行 carry 链**。
- **短步长跨块向量化**：len≥16 时块内沿 j 连续向量化；len=8/4/2/1 时一个块窄于一个向量组，改为**跨块**——固定 j 时各块的 a/b 操作数按 2*len 跨步，各块 zeta 是连续的 zetas 项（逆 NTT 用负跨步加载并取负）。把 64/128/256 次单 lane 迭代变成 8/8/8 次满组迭代。
- **点乘与加法**（[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/poly_rvv.c)）：`poly_pointwise_montgomery`（9.9%）与 `poly_add`（4.0%）是 256 元素的直循环，用同一 Montgomery 内核与 e32 加法向量化。参考 `poly.c` 按路径包含，使其自身的引号包含在 dilithium/ 内解析——DKE 顶层有同名头文件且在包含路径上更靠前。

结果：端到端 **1.74×/1.71×/1.95×**（此前 0.82–1.0×），完整 KAT 3/3 通过，90 样本/侧。仍为 below_target，如实记录。

### 已定位但尚未移植

新画像里 Keccak-f1600 20.1% + shake128_squeezeblocks 6.2%。DKEX 的 Keccak 已是**命名变量常量下标**形式（不是 kem-19 那种 `%5` 循环），所以 kem-19 的 16.8× 展开收益在此不适用；剩余空间是全 24 轮展开并折叠轮常量，量级有限。`rej_uniform` 4.1%、`sm3_bit` 3.4% 亦未动。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| DKEX-128<br>DKEX-256<br>DKEX-512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/drng_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/poly_rvv.c)<br>[polyvec_inline.c](../../../../vendor/ngcc-opt-rva23/kex-04/polyvec_inline.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| DKEX-128 | 1.74× | 90 |
| DKEX-256 | 1.70× | 90 |
| DKEX-512 | 1.95× | 90 |
均为 below_target（NTT/Keccak 主热点 K3 收益有限）。验证口径与测量条件见[性能入口说明](../../README.md)。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
