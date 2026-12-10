# ZC-DM（hash-30）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-30/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

热点为 ZuD 置换 `ZuD1280_plain_Permute_*` / `ZuD1536_plain_Permute_*`，每轮 **iota → chi → rho → theta → rho**。两种状态规模：1280 为 5×4 = 20 lane，1536 为 3×8 = 24 lane。

### 先否定的路线：RVV m8 gather

首版按向量化实现：chi 与 theta parity 都是 stride-C 循环，用 `vrgather.vv` 取移位副本，rho 用一次 gather + 一次 `vror.vv`，每轮仅约 31 条向量指令。**实测端到端 0.05×（1280）/ 0.52×（1536），严重负收益**；置换微基准 7206 ns vs 参考 5266 ns。原因是 K3 上 **m8 `vrgather.vv` 约 146 cycles/op（m4 约 43、m2 约 15；成本随 LMUL 而非 vl 变化）**，指令条数少但单条极贵。该版本已废弃。

### K3 `vrgather.vv` 实测单价（后续候选共用此结论）

独立微基准，cpu3、2.2 GHz、`CLOCK_MONOTONIC_RAW`，每轮 `I = vadd.vx(I,1)` 形成串行依赖以防编译器外提，再减去不含 gather 的同构循环基线：

| 配置 | cycles/op |
| --- | ---: |
| e8 m8 vl=256 | 146.9 |
| e8 m8 vl=20 | 146.3 |
| e64 m8 vl=20 | 146.2 |
| e8 m4 vl=20 | 43.0 |
| e64 m2 vl=8 | 15.0 |

**成本随 LMUL 变化，与 vl 和 SEW 基本无关。** 推论：(1) 大 LMUL gather 必须避免，宁可用标量或多次小 LMUL 操作；(2) 把大量查表塞进一次 m8 gather 并不能摊薄成本——hash-21 Neulaser 的 256 字节 S 盒虽恰好装满 VLEN=256 的 e8 m8，10 个独立 `nl_F` 摊下来仍约 14.7 cycles/次，不优于标量；(3) 早期文档中"约 38 cycles/op"是由 ZC 端到端回归间接推算的估值，现以本直接测量取代。

### 采用路线：标量寄存器驻留（aarch64 已验证）

aarch64 侧 `asm/permute.S` 为**纯标量**（0 个向量寄存器），20 lane 常驻 GPR，收益 2.43×。K3 标量约 3.75 IPC，此路线可直接移植。`asm/zud.S`（由 `asm/gen_zud.py` 生成）：

- **全状态寄存器驻留**：1280 用 s0–s11 + a0–a7 承载 20 lane，t0–t6 作临时；1536 用 s0–s11 + a0–a7 + t0–t3 承载 24 lane，t4/t5/t6/ra 作临时（ra 入栈保存）。整个置换期间状态不落内存。
- **rho 置换 → 寄存器重命名**：把 src 映射分解为若干循环，每个 m-循环只需 m 次 `rori` + 1 次 `mv`（先寄存循环首元素，再顺次写入），不动点就地旋转。1280 的 rho 为 20 条指令，1536 为 18 条。
- **chi / theta → andn/xor 网络**：zbb `andn` 一条完成 `~b & a`。
- **iota 用 12 位立即数**：12 个轮常量均 ≤ 0x3C0，故 `xori` 直接注入，**无需轮常量指针**，省出一个寄存器。
- **12 轮全展开 + 跳转表分派**：`Nrounds(nr)` 语义为使用**最后 nr 个**轮常量，故按 `12−nr` 跳入对应轮标签，顺序落到末尾；`6rounds`/`12rounds` 分别以 nr=6/12 进入同一内核。nr 钳制到 12，nr=0 在建栈帧前返回。

### 两个必须区分的正确性细节

1. **chi 语义两变体不同**：1280 先把 b0..b4 读入快照再统一写回（**同时更新**）；1536 是 `a0 ^= (~a1)&a2; a1 ^= (~a2)&a0; a2 ^= (~a0)&a1` 的**顺序原地链**，后步读到已更新的前驱。生成器按变体分别发射。
2. **theta 必须先算全部列 parity 再施加**：e_g 依赖第 (g−1) mod C 列的 parity，若按组顺序边算边写，后续组会读到已被修改的 lane。1280 的 4 个 parity 存寄存器；1536 的 8 个 parity 超出 4 个临时寄存器，**暂存栈上 8 个槽**再回读。

汇编入口：[asm/zud.S](../../../../vendor/ngcc-opt-rva23/hash-30/asm/zud.S)。配置声明的 ISA 要求：`zbb`（**纯标量，不依赖向量扩展**）。

## 三候选共用内核

hash-30（ZC-DM）、hash-31（ZC-DMC）、hash-32（ZC-EDMC）的 `ZuD1280-plain.c` 经 md5 验证**字节完全相同**，公开符号名也一致。因此一份 `asm/zud.S` + 一份 glue 覆盖三个候选共 18 个参数集；三份 overlay 的 asm 为同一文件。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| ZC-DM-1280-512<br>ZC-DM-1280-768<br>ZC-DM-1280-1024 | [glue/ZuD-1280/plain/ZuD1280-plain.c](../../../../vendor/ngcc-opt-rva23/hash-30/glue/ZuD-1280/plain/ZuD1280-plain.c) |
| ZC-DM-1536-512<br>ZC-DM-1536-768<br>ZC-DM-1536-1024 | [glue/ZuD-1536/plain/ZuD1536-plain.c](../../../../vendor/ngcc-opt-rva23/hash-30/glue/ZuD-1536/plain/ZuD1536-plain.c) |

替换由 `tests/make_overlays.py` 生成，**只替换三个 Permute 函数体**，`OverwriteBytes`/`ExtractBytes`/`ExtractAndAddBytes` 等其余函数逐字保留。glue 目录**镜像参考布局**（`glue/ZuD-1280/plain/`），并原样复制 `ZuD1280.h`、`ZuD1280-plain.h`，使 `#include "../ZuD1280.h"` 在 overlay 树内解析——harness 的 `safe_input` 禁止 include 路径逃出优化树，故不能直接指向 `vendor/ngcc`。

## 验证

- 独立 oracle（`tests/rva23/hash-30/oracle.c`）：从已发布 plain 实现重新推导参考轮函数，1280 与 1536 各 300 个随机状态 × 轮数 0..14（含 nr>12 的钳制路径），全部逐位一致。
- 完整 KAT 通过（6 参数）；配对测量含逐样本正确性与确定性公开输出校验。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| ZC-DM-1280-512 | 1.180× | below_target | 90 |
| ZC-DM-1280-768 | 1.254× | below_target | 90 |
| ZC-DM-1280-1024 | 1.350× | below_target | 90 |
| ZC-DM-1536-512 | 5.463× | target | 90 |
| ZC-DM-1536-768 | 6.959× | target | 90 |
| ZC-DM-1536-1024 | 8.192× | target | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`，AB/BA 交替。

**1280 诚实记为 below_target**：组件级置换微基准为 13.58×（12 轮）/ 12.80×（6 轮），但 1280 的参考 `chi/rho/theta` 为 `static inline`，gcc -O2 已把 20 lane 较好地保留在寄存器中，端到端可压缩空间小，实测仅 1.18–1.35×。1536 为 24 lane、8 个 chi 组，参考溢出严重，故端到端达 5.46–8.19×。两者均为真实正收益且 KAT 通过，按实际状态归档。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
