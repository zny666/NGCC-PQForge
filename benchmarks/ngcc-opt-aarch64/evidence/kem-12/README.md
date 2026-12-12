# CTL（kem-12）优化说明

[English](README-en.md) · [最终 CSV](../../comparison.csv)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CTL-257-512 | 1.13x | 90 |
| CTL-3329-2048 | 0.59x | 15 |
| CTL-769-1024 | 1.07x | 90 |

在既有 GMP 范数复用、对称平方与融合行更新基础上，n≥32 的精确整数负循环卷积采用带符号平衡 Kronecker 打包。基数位宽按两输入最大位长、ceil(log2 n) 和保护位确定，保证每个卷积系数绝对值小于半基数。一次 GMP 大整数乘法后逐个提取平衡数字，再按 x^n+1 折叠；平方复用同一打包输入。小系数 Babai 行更新也采用精确打包卷积，最后统一缩放与相减；小维度、重叠与分配失败沿用原有路径。浮点运算顺序与停止条件保持一致。

| 参数 | 增量均值提升 | 增量中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| CTL-3329-2048 | 1.448× | 1.420× | 15 |

本次采用源码：[glue/CTL-3329-2048/ntru_solver_macos.cpp](../../../../vendor/ngcc-opt-aarch64/kem-12/glue/CTL-3329-2048/ntru_solver_macos.cpp)。

倍数相对上一轮已采用的 AArch64 实现。Apple M4 Pro/macOS，单线程、未绑核；每侧 3 批 × 5 样本交替执行，正式测量串行，消息 56 字节。端到端为同一样本三项 API 耗时之和。CSV 为 µs，cycle 按 4.5 GHz 估算。

新增 ASan/UBSan 对照共 1040 例，核验乘法、平方、带符号极值行更新、精确范数、输出、轮次与停滞计数；额外维度 31/32/33/63/64/65/127/128/257/512 覆盖门限及非二次幂，并包含超过千位的大整数。

完整 API 对照 12 例通过，比较输出字节、长度、状态码、DRNG 与篡改输入；1 个参数的完整 KAT 均通过，按提交清单规则核验规范化 SHA-256，并保存原始文件 SHA-256。


源码、模块与原始样本均绑定 SHA-256；详细证据保存在工作区外 `<cache>/pqforge-arm-optimization/bag-dove-ctl-deep/`: `confirmation/kem-12/<parameter>/receipt.json`, `optimized/kem-12/kem-12.build.json`, `baseline.json`, `api-diff.json`, `kat.json`.
