# CTL（kem-12）RVA23 优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CTL-257-512 | 1.03x | 15 |
| CTL-3329-2048 | 1.47x | 15 |
| CTL-769-1024 | 0.90x | 15 |

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-12/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

热点为 NTRU 求解器（`ntru_solver.c`）的范数下降：精确整数负循环卷积与 Babai 行更新，全部走 GMP 大整数。

- **方法移植自 aarch64，且完全 ISA 中立**（纯 C + GMP，无 NEON、无汇编、无内建向量），因此可直接搬到 K3。
- **带符号平衡 Kronecker 代换**（`negacyclic_mul_packed`）：把 n 个系数打包进**一个** GMP 大整数，基数位宽 `width = ba + bb + ceil(log2 n) + 2`（ba/bb 为两输入的最大位长，含 2 位保护位），保证每个卷积系数绝对值严格小于半基数，故带符号数字提取无歧义。一次 `mpz_mul` 后逐个 `mpz_fdiv_r_2exp` 提取平衡数字（检测第 width−1 位决定减基数），再按 x^n+1 折叠（i≥n 时减到 r[i−n]）。
- **对称平方复用**：`negacyclic_mul(a, a, n)` 只打包一次操作数（`a==b` 时 `mpz_mul(product, pa, pa)`）；n<32 的回退路径也只遍历 j≥i 并对 i≠j 项 `mpz_mul_2exp(tmp,1)`，把对称对只算一次。
- **融合行更新**：`poly_sub_mul_smallk_inplace_scaled` 在 n≥32 且 dst/a 不重叠时走打包卷积，再统一 `mpz_mul_2exp` 缩放与 `mpz_sub`；回退路径把每行**先缩放一次**，再用 `mpz_submul_ui`/`mpz_addmul_ui` 融合乘累加，取代逐元素 `mpz_mul_si` + `mpz_mul_2exp` + `mpz_add/sub`。符号与 x^n+1 折叠方向由 `(k<n) == (factor>=0)` 统一判定。
- **分派门限**：`n >= 32` 才走打包路径；小维度、重叠、分配失败沿用原有精确路径。浮点运算顺序与停止条件保持不变。

## 移植时的两处必要适配

1. **文件选择**：aarch64 overlay 改的是 `ntru_solver_macos.cpp`，但 `vendor/ngcc/kem-12/Makefile` 只在 **Darwin** 上把 `ntru_solver.c` 替换为该 cpp；Linux/K3 构建的是 `ntru_solver.c`。两份文件仅差约 129 行（113 位软件算术），三个卷积内核位置一致，故按函数边界把 aarch64 的 `negacyclic_mul_packed` / `negacyclic_mul` / `poly_sub_mul_smallk_inplace_scaled` **整段拼接**进 Linux 版，而非重新推导。拼接块用到 `bool`/`uintptr_t`，已补 `<stdbool.h>`/`<stdint.h>`。
2. **Q 字面量后缀**：本机 gcc 15.2 **没有内建 `__float128`**（compat 头将其 typedef 为 long double），因此在 C 与 C++ 模式下都拒绝 `1e-60Q` 这类后缀，`-fext-numeric-literals` 也无效（aarch64 侧用的是 clang）。harness 无法传该 flag，故把 14 处 Q 字面量替换为**精确十六进制 long double 字面量**（如 `3.1415926535897932384626433832795028841971693993751Q` → `0x1.921fb54442d18469898cc51701b8p+1L`）。这些十六进制值由板端 `strtold` 对原十进制串求值后以 `%La` 打印得到，binary128 位模式完全相同，属标准 C99 拼写，**精度无损**。

> 环境记录：同一原因导致**参考实现当前也无法在本机重新构建**（直接以 harness 同款 flag 编译原始 `vendor/ngcc/kem-12/.../ntru_solver.c` 同样报 Q 后缀错误）。冻结基线模块 `build/modules/kem-12/lib/*.so` 完好，配对测量使用冻结基线，不受影响。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| CTL-257-512<br>CTL-3329-2048<br>CTL-769-1024 | [glue/ntru_solver.c](../../../../vendor/ngcc-opt-rva23/kem-12/glue/ntru_solver.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-12/glue/auxfunc.c) |

仅 CTL-3329-2048 的 n≥32 触发打包路径；CTL-257-512 / CTL-769-1024 维度较小，本轮不接入。替换由 `tests/make_overlays.py` 生成，改动共 127 行：2 行 include、11 处字面量拼写（14 个 Q 后缀）、3 个卷积内核。其余全部逐字保留。

汇编入口：[asm/ctl.S](../../../../vendor/ngcc-opt-rva23/kem-12/asm/ctl.S) 为占位 leaf（本次收益来自 ISA 中立的算法层改动）。配置声明的 ISA 要求：无（`required_features: []`）。构建需 `source <deps>/env.sh` 提供 GMP 头与库路径。

## 验证

- 完整 KAT 通过（CTL-3329-2048，`RESULT kem-12 CTL-3329-2048 PASS`）。
- 配对测量含逐样本正确性与确定性公开输出校验。
- aarch64 侧同方法另有 1040 例 ASan/UBSan 对照与 12 例完整 API 对照（见 aarch64 evidence），本移植未改动其算法语义。

## 第二轮：接入共享硬件 SM3（增量 1.054×）

第一轮只移植了 ISA 中立的 Kronecker 求解器；aarch64 侧的另一部分收益来自 SM3/DRNG。本轮把 `auxfunc.c` 的软件 `sm3_bit_compress` 换成共享 K3 硬件内核 [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（zvksh 草案编码），兼容性逐项核对（同 IV、同变体常量、同大端装载、同链式、同签名），只替换压缩函数体。

| 操作 | 第一轮 | 本轮累计 | 增量 |
|---|---:|---:|---:|
| keygen | 1.190× | 1.256× | 1.055× |
| encaps | 1.070× | 1.071× | 1.001× |
| decaps | 1.209× | 1.213× | 1.003× |
| **end_to_end** | **1.190×** | **1.254×** | **1.054×** |

确认运行 `--qualify --samples 5 --batches 3 --workers 1 --cpu 2`（keygen 单样本约 5.5 s，沿用慢算法 3×5 口径），完整 KAT 通过。仍为 below_target：剩余耗时在 GMP 大整数范数下降，SM3 只占小部分。

## 覆盖扩展:三个 CTL 参数集

原先只覆盖 `CTL-3329-2048`。本轮补齐 `CTL-257-512` 与 `CTL-769-1024`。

**不需要逐参数重新推导求解器常数**:三个参数目录下的 `ntru_solver.c`、`auxfunc.c`、`drng.c`、`fft.c`、`ng_poly.c` 在 CRLF 规范化后**逐字节相同**(只有 `keygen.c` 不同,而它不被替换)。现有胶水的改动也与参数无关——只是把 `Q` 字面量换成精确十六进制 long double(板上 gcc 15.2 无 builtin `__float128`,`-fext-numeric-literals` 仅 C++ 有效),并补 `<stdbool.h>`/`<stdint.h>`。函数名 `solve_ntru_3329_2048_clean` 是**参考自带的名字**,三份文件里都一样,不是胶水专属常数。

因此把胶水从 `glue/CTL-3329-2048/` 移到 `glue/`,改用 `default.replace` 覆盖三个参数。

**结果**:完整 KAT 3/3 通过。CTL-257-512 1.043×、CTL-769-1024 1.042×、CTL-3329-2048 1.203×(均为 below_target 的真实正增量)。剩余耗时在 GMP 大整数范数下降,SM3 与 Kronecker 求解器只占小部分。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 操作 | 均值提升 | 状态 | N |
| --- | --- | ---: | --- | ---: |
| CTL-257-512 | keygen | 1.043× | below_target | 15 |
| CTL-257-512 | encaps | 1.062× | below_target | 15 |
| CTL-257-512 | decaps | 1.028× | below_target | 15 |
| CTL-257-512 | **end_to_end** | **1.043×** | below_target | 15 |
| CTL-3329-2048 | keygen | 1.203× | below_target | 15 |
| CTL-3329-2048 | encaps | 1.069× | below_target | 15 |
| CTL-3329-2048 | decaps | 1.206× | below_target | 15 |
| CTL-3329-2048 | **end_to_end** | **1.203×** | below_target | 15 |
| CTL-769-1024 | keygen | 1.042× | below_target | 15 |
| CTL-769-1024 | encaps | 1.073× | below_target | 15 |
| CTL-769-1024 | decaps | 1.032× | below_target | 15 |
| CTL-769-1024 | **end_to_end** | **1.042×** | below_target | 15 |

**诚实记为 below_target**：为真实正收益且完整 KAT 通过，但未达 2.5× 门槛。aarch64 侧公布的 1.448× 是**相对上一轮已采用实现**的增量，且其 3.07× decaps 还包含本轮未移植的 NEON SM3/DRNG 批处理；本轮只移植 ISA 中立的 Kronecker 求解器部分，故对参考的净收益为 1.19×。


确认运行 `--qualify --samples 5 --batches 3 --workers 1 --cpu 2`，AB/BA 交替。**采样口径说明**：CTL-3329-2048 的 keygen 单样本约 9 秒，30×3 协议需约 30 分钟；采用 3 批 × 5 样本（每侧 15），与 aarch64 CTL 证据口径及本仓库慢算法既有 `samples=15` 行一致。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
