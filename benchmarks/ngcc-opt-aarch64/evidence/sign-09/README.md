# DOVE（sign-09）优化说明

[English](README-en.md) · [最终 CSV](../../comparison.csv)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| dove_classic_128 | 0.57x | 9 |
| dove_classic_256 | 3.75x | 15 |
| dove_classic_512 | 2.64x | 15 |
| dove_pkc_skc_128 | 0.47x | 9 |
| dove_pkc_skc_256 | 1.42x | 15 |
| dove_pkc_skc_512 | 1.94x | 15 |

在既有四行矩阵分块、classic Pi2 复用与 SM3 汇编基础上，GF(256) 半字节寄存器表改用 ASIMD PMULL 生成。半字节乘积及其 ×16 乘积的次数上界允许一次 0x1b 折叠；任意 GF(256) 乘法继续使用完整约简。256 参数采用八行 ×32 字节，512 参数采用四行 ×64 字节分块，共享半字节拆分；边界数据在进入乘加内循环之前补零，减少循环内复制与寄存器溢出。classic-256 的 Pi3 密钥生成跨全部 96 个 Pi3 缓存 Tᵗ 的乘法表，并按 k1 分组缓存 Bₖ 表，将两项矩阵乘积融合累加；表准备从 192 组降为 11 组，使用 960 KiB 缓存空间，分配失败沿用普通矩阵路径。表仅通过寄存器查表访问；重叠存储、分配失败和 DOVE128 保留既有路径。

| 参数 | 增量均值提升 | 增量中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| dove_classic_256 | 1.634× | 1.699× | 15 |
| dove_classic_512 | 1.228× | 1.198× | 15 |
| dove_pkc_skc_256 | 1.049× | 1.051× | 15 |
| dove_pkc_skc_512 | 1.163× | 1.144× | 15 |

本次采用源码：[glue/blas_neon.h](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/blas_neon.h) · [glue/matrix_panel.h](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/matrix_panel.h) · [glue/matrix_panel_8x32.inc](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/matrix_panel_8x32.inc) · [glue/matrix_panel_4x64.inc](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/matrix_panel_4x64.inc) · [glue/keygen_classic256.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/keygen_classic256.c) · [glue/keygen_pi3.inc](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/keygen_pi3.inc)。

倍数相对上一轮已采用的 AArch64 实现。Apple M4 Pro/macOS，单线程、未绑核；每侧 3 批 × 5 样本交替执行，正式测量串行，消息 56 字节。端到端为同一样本三项 API 耗时之和。CSV 为 µs，cycle 按 4.5 GHz 估算。

新增 ASan/UBSan 与保护页对照共 263768 例，每个变体覆盖全部 65,536 个 GF(256) 乘法组合及矩阵边界、零维度和重叠；另有 32 例固定尺寸融合 Pi3 保护页对照，覆盖零、全一、稀疏与随机矩阵。

完整 API 对照 48 例通过，比较输出字节、长度、状态码、DRNG 与篡改输入；4 个参数的完整 KAT 均通过，按提交清单规则核验规范化 SHA-256，并保存原始文件 SHA-256。


源码、模块与原始样本均绑定 SHA-256；详细证据保存在工作区外 `<cache>/pqforge-arm-optimization/bag-dove-ctl-deep/`: `confirmation/sign-09/<parameter>/receipt.json`, `optimized/sign-09/sign-09.build.json`, `baseline.json`, `api-diff.json`, `kat.json`.
