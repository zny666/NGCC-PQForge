# Laurus（hash-14）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-14/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

热点为 `F1600_StatePermute`（16 轮，25 个 64 位字，iota → chi → theta → pi）。Laurus 的该函数与 Litchi（hash-15）**功能完全相同**：RC 表、`theta[5][5]`、pi 公式 `B[((i+2j)%5)*5 + ((3i+3j)%5)]` 一致，源码仅差尾部空白。aarch64 侧两个候选的 `asm/permutation.S` 经 `cmp` 验证**字节完全相同**，证明一份实现可服务两者。

因此本候选**直接采用与 hash-15 相同的 RVV 内核**，两份 overlay 的 `asm/f1600.S` 为同一文件。完整方法说明见 [hash-15 证据](../hash-15/README.md)，要点：

- **chi 按 stride-5 列组独立、theta 按连续行组独立**，两者都落在连续 5 字切片上，用 vl=5（e64 m2）处理，无跨 lane 重排。
- **chi 布尔网络化简**：共享 6 个 AND 项后 17 条向量指令覆盖全部 25 字。
- **chi→theta 寄存器直传**：chi 的 5 个输出即 theta 的 5 个行输入，省掉每轮 5 次 store + 5 次 load 的内存往返。
- **theta 广播留在向量域**：`vrgather.vv` 对全零索引广播 parity，避免 `vmv.x.s`/`vmv.v.x` 的标量往返延迟；旋转用 zvbb `vror.vv`。
- **pi 为单次 25 lane `vrgather.vv`**，严格遵守 K3 的 vd 不与 vs2/vs1 重叠约束（否则 SIGILL）。
- 参考实现的 A[25]+B[25] 双缓冲与 25 次 pi 移动被完全消除。此前对 C 施加 `always_inline` 的尝试在 K3 上为 0.82×（负收益，双缓冲导致溢出），本次为不同变换。

汇编入口：[asm/f1600.S](../../../../vendor/ngcc-opt-rva23/hash-14/asm/f1600.S)。配置声明的 ISA 要求：`v`、`zvbb`。

## 第二轮优化（与 hash-15 共用内核）

内核已消除 gather 开销：theta 广播改用 `vmv.x.s`/`vmv.v.x` 与 `vxor.vx`，pi 改为原地走其单个 24-循环（48 条标量访存取代 m8 `vrgather` 与两次 vtype 切换）。详见 [hash-15 证据](../hash-15/README.md)。本候选 4 个参数由 3.72–3.77× 升至 **4.50–4.52×**。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| Laurus-512 | [glue/Laurus-512/laurus_512.c](../../../../vendor/ngcc-opt-rva23/hash-14/glue/Laurus-512/laurus_512.c) |
| Laurus-768 | [glue/Laurus-768/laurus_768.c](../../../../vendor/ngcc-opt-rva23/hash-14/glue/Laurus-768/laurus_768.c) |
| Laurus-1024 | [glue/Laurus-1024/laurus_1024.c](../../../../vendor/ngcc-opt-rva23/hash-14/glue/Laurus-1024/laurus_1024.c) |
| Laurus-XOF | [glue/Laurus-XOF/laurus_xof.c](../../../../vendor/ngcc-opt-rva23/hash-14/glue/Laurus-XOF/laurus_xof.c) |

注意本候选的参数标签沿用目录名（`Laurus-512` 等），与 hash-15 的 `litchi_512` 风格不同。替换由 `tests/make_overlays.py`（与 hash-15 共用）从参考源码生成，**只替换 F1600_StatePermute 函数体**，其余字节保持原样。

## 验证

- 独立微基准（hash-15 `tests/rva23/hash-15/bench.c`）：200 个随机 25 字状态逐位一致；该内核即本候选所用内核。
- 完整 KAT 通过（4 参数）；配对测量含逐样本正确性与确定性公开输出校验。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| Laurus-512 | 4.502× | target | 90 |
| Laurus-768 | 4.500× | target | 90 |
| Laurus-1024 | 4.501× | target | 90 |
| Laurus-XOF | 4.516× | target | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`，AB/BA 交替。本候选此前从未在 K3 上尝试过优化。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
