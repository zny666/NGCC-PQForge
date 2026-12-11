# COMPASS-KEM（kem-11）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-11/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

此前只接入共享硬件 SM3（auxfunc.c/drng.c），端到端 2.73–3.28×。perf 显示替换后 SM3 仍占 55%：硬件压缩 30%、**软件包装 `sm3_bit` 25%**；NTT/归约另占 24%。本次把这两处都做了。

- **XOF 分组模板化**（[xof_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/xof_rvv.c)）：`xof_absorb` 一次索取 XOF_BUFFER_SIZE=8192 字节，即每个矩阵条目 256 个计数器块，而 `gen_matrix` 在 keygen 与 encaps 各跑 K×K 个条目。参考实现每个计数器都重建整个 64 字节填充分组（memset 64、memcpy 消息、填充位、第二次 memset、两个大端长度写入、32 个大端摘要字节写入），而实际只有 4 个计数器字节在变。改为**一次构建分组模板**，每轮只补计数器、重置 IV、压缩、用字写入输出。消息非字节对齐、或消息+计数器+填充超出一块时，完整回退参考实现；域分隔、计数器顺序、截断与末尾 normalize 全部保持不变。
- **归约内联**（[reduce_inline.h](../../../../vendor/ngcc-opt-rva23/kem-11/reduce_inline.h)）：`reduce.h` 把 `montgomery_reduce`/`barrett_reduce` 定义为命名空间化的**非内联导出函数**，于是 NTT 里每次 fqmul、poly.c 里每次系数归约都要付一次调用。先包含 `reduce.h` 让其 include guard 生效，再重定义宏并拼入参考 `ntt.c`/`poly.c`，函数体逐表达式照抄（含 int16_t 截断）。
- **RVV NTT/逆 NTT**（[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/ntt_rvv.c)，SEW=16）：蝶形在块内沿 j 向量化，两半都连续，块的 zeta 作标量操作数。Montgomery 用 16 位高/低半积而非扩宽：`lo=low16(b*zeta)`、`hi=high16(b*zeta)`、`m=low16(lo*QINV)`，结果为 `hi - high16(m*q) - (lo < low16(m*q))`，与参考的 `(b*zeta - m*q)>>16` 及 int16 截断逐位一致，9 条向量指令、蝶形内不切换 SEW。Barrett 扩宽计算 `((int32)v*a + 2^25)>>26`，再用 `vnsrl` 移位 0 复现 int16 截断。q=3329 保留参考的惰性前向蝶形与逆归约只处理 sum，q=7681 两者都归约，与参考两个 `#if` 分支一致。
- 参考翻译单元整体保留（重命名），zetas 表、basemul 与全部采样边界仍是提交原样。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-11/asm/sm3.S)。配置声明的 ISA 要求：`v`、`zvksh`。

### 移植要点

`ntt.h` 通过 `COMPASS_KEM_NAMESPACE` 宏映射 `ntt`/`invntt`/`zetas`/`basemul`。必须先包含 `ntt.h`（其 guard 阻止参考 `ntt.c` 再次定义这些宏），再重命名参考定义，最后恢复映射来定义替换版本；否则替换版会落在未命名空间符号上成为死代码，KAT 仍通过但毫无收益。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| COMPASS-KEM-128<br>COMPASS-KEM-256<br>COMPASS-KEM-384<br>COMPASS-KEM-512 | [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/drng_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/ntt_rvv.c)<br>[poly_inline.c](../../../../vendor/ngcc-opt-rva23/kem-11/poly_inline.c)<br>[xof_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/xof_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| COMPASS-KEM-128 | 5.16× | 90 |
| COMPASS-KEM-256 | 5.41× | 90 |
| COMPASS-KEM-384 | 4.78× | 90 |
| COMPASS-KEM-512 | 4.90× | 90 |
确认运行：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验。4/4 参数达标（target）。

分量收益（keygen / encaps / decaps）：128 = 5.25×/5.03×/4.90×，256 = 5.45×/5.33×/5.23×，384 = 4.96×/4.75×/4.56×，512 = 5.07×/4.97×/4.80×。相对此前采用实现（仅硬件 SM3）的增量为 1.37–1.65×。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
