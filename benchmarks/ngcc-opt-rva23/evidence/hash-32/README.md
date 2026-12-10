# ZC-EDMC（hash-32）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-32/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

热点为 ZuD 置换 `ZuD1280_plain_Permute_*` / `ZuD1536_plain_Permute_*`，每轮 **iota → chi → rho → theta → rho**；1280 为 5×4 = 20 lane，1536 为 3×8 = 24 lane。

本候选的 `ZuD1280-plain.c` 与 hash-30（ZC-DM）、hash-31（ZC-DMC）经 md5 验证**字节完全相同**，公开符号名一致，故**直接采用同一份标量内核** `asm/zud.S`（三份 overlay 的 asm 为同一文件）。完整方法、被否定的 RVV 路线与正确性细节见 [hash-30 证据](../hash-30/README.md)，要点：

- **先否定 RVV m8 gather 路线**：chi/theta parity 为 stride-C 循环，向量化后每轮仅约 31 条指令，但 K3 上 m8 `vrgather.vv` 约 146 cycles/op（m4 约 43、m2 约 15；成本随 LMUL 而非 vl 变化），实测端到端 0.05×（1280）/ 0.52×（1536），严重负收益，已废弃。
- **采用标量寄存器驻留**（aarch64 `asm/permute.S` 为纯标量、已验证 2.43×）：1280 的 20 lane 常驻 s0–s11 + a0–a7，1536 的 24 lane 常驻 s0–s11 + a0–a7 + t0–t3，整个置换期间状态不落内存。
- **rho 置换 → 寄存器重命名**：src 映射分解为循环，每个 m-循环仅 m 次 `rori` + 1 次 `mv`。
- **chi/theta → zbb `andn`/`xor` 网络**；**iota 用 12 位立即数**（常量均 ≤ 0x3C0），无需轮常量指针。
- **12 轮全展开 + 跳转表分派**，匹配 `Nrounds(nr)` 使用最后 nr 个轮常量的语义；nr 钳制到 12，nr=0 在建栈帧前返回。
- **两个必须区分的正确性细节**：1280 的 chi 为快照式同时更新，1536 为顺序原地链（后步读已更新前驱）；theta 必须先算出全部列 parity 再施加，1536 的 8 个 parity 超出临时寄存器数，暂存栈上 8 槽。

汇编入口：[asm/zud.S](../../../../vendor/ngcc-opt-rva23/hash-32/asm/zud.S)。配置声明的 ISA 要求：`zbb`（**纯标量，不依赖向量扩展**）。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| ZC-EDMC-1280-512<br>ZC-EDMC-1280-768<br>ZC-EDMC-1280-1024 | [glue/ZuD-1280/plain/ZuD1280-plain.c](../../../../vendor/ngcc-opt-rva23/hash-32/glue/ZuD-1280/plain/ZuD1280-plain.c) |
| ZC-EDMC-1536-512<br>ZC-EDMC-1536-768<br>ZC-EDMC-1536-1024 | [glue/ZuD-1536/plain/ZuD1536-plain.c](../../../../vendor/ngcc-opt-rva23/hash-32/glue/ZuD-1536/plain/ZuD1536-plain.c) |

替换由 `tests/make_overlays.py`（与 hash-30 共用）生成，**只替换三个 Permute 函数体**，其余函数逐字保留。glue 目录镜像参考布局并原样复制 `ZuD1280.h`/`ZuD1280-plain.h`（1536 同理），使相对 include 在 overlay 树内解析——harness 的 `safe_input` 禁止 include 路径逃出优化树。

## 验证

- 独立 oracle（hash-30 `tests/rva23/hash-30/oracle.c`）：1280 与 1536 各 300 随机状态 × 轮数 0..14（含钳制路径）逐位一致；该内核即本候选所用内核。
- 完整 KAT 通过（6 参数）；配对测量含逐样本正确性与确定性公开输出校验。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| ZC-EDMC-1280-512 | 1.211× | below_target | 90 |
| ZC-EDMC-1280-768 | 1.212× | below_target | 90 |
| ZC-EDMC-1280-1024 | 1.273× | below_target | 90 |
| ZC-EDMC-1536-512 | 5.501× | target | 90 |
| ZC-EDMC-1536-768 | 6.747× | target | 90 |
| ZC-EDMC-1536-1024 | 7.873× | target | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`，AB/BA 交替。

**1280 诚实记为 below_target**：参考的 `chi/rho/theta` 为 `static inline`，gcc -O2 已把 20 lane 较好保留在寄存器中，端到端可压缩空间小（1.21–1.27×）。1536 为 24 lane、8 个 chi 组，参考溢出严重，端到端达 5.50–7.87×。两者均为真实正收益且 KAT 通过。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
