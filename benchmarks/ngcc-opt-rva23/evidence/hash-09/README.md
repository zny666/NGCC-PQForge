# Eijen（hash-09）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-09/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

热点为 `eijen_permutation`：16 轮，每轮 `eijen_columns`（8 个独立 4 字列上的 MixQuad ARX）→ `eijen_sigma`（32 字置换）→ `eijen_linear_layer`（每列 4 字异或混合）→ `eijen_sigma`。

### 位置优先布局

把 32 字状态按**位置**而非按列打包：`P_pos[col] = s[4*col+pos]`，即 4 个 **e64 m2、vl=8** 向量（8 列各占一条 lane）。用 `vlse64.v`（步长 32 字节）装载、`vsse64.v` 存回。于是：

- **MixQuad 完全逐元素**：15 条向量指令覆盖全部 8 列。两组的旋转常量与轮常量不同（列 0–3 用 `(36,54,45,44,18,9)`+RC0，列 4–7 用 `(56,46,54,34,19,51)`+RC1），故用 **`vror.vv` 配逐 lane 旋转量向量**、`vxor.vv` 配逐 lane 轮常量向量，而非 `vror.vi`。
- **线性层 7 条指令**：`x = P0^P1^P2^P3`（3 条）后 4 个向量各 `^= x`。

### 关键发现：sigma 不需要 m8

首版把 P0..P3 放在 v8/v10/v12/v14，利用它们恰好别名 m8 组 v8 的 32 lane，用**单次 m8 `vrgather.vv`** 完成 sigma，并在 m2/m8 之间来回 `vsetvli`。实测端到端仅 **1.15×**。

分析置换后发现：**sigma 把每个位置向量恰好从另一个位置向量映射而来**——`P0←P2`、`P1←P0`、`P2←P1`、`P3←P3`，各自的 lane 置换为 `[5,6,7,0,1,2,3,4]`、恒等、`[7,0,1,2,3,4,5,6]`、`[4,5,6,7,0,1,2,3]`。因此 sigma **只需 8-lane 的 m2 gather**，根本不必升到 m8。

改为**双寄存器 bank 交替**（v8/v10/v12/v14 与 v16/v18/v20/v22）：每次 sigma 从当前 bank 写入另一 bank，天然满足 K3 的 **vrgather vd 不得与 vs2/vs1 重叠**约束；`P1←P0` 为恒等，退化成一条 `vmv.v.v`。每次 sigma 仅 3 gather + 1 move，**全程 m2 vl=8，零 vtype 切换、零 m8**。

收益从 1.15× 跃升到 **2.54–2.60×**，印证 K3 上 m8 gather（约 146 cycles/op（m4 约 43、m2 约 15；成本随 LMUL 而非 vl 变化），见 hash-30 证据）与 LMUL 切换是主要开销。

汇编入口：[asm/eijen.S](../../../../vendor/ngcc-opt-rva23/hash-09/asm/eijen.S)（由 `asm/gen_eijen.py` 生成，sigma 的源向量与 lane 索引直接从参考 `eijen_sigma` 源码解析推导，不手工转录）。配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| Eijen-256<br>Eijen-384<br>Eijen-512<br>Eijen-768<br>Eijen-1024 | [glue/eijen_ref.c](../../../../vendor/ngcc-opt-rva23/hash-09/glue/eijen_ref.c) |

五个参数的参考 `eijen_ref.c` **字节完全相同**（md5 一致），故共用一份替换源码。改动仅 9 行：把 `eijen_permutation` 函数体换成 `pqf_eijen_perm(state)` 调用并加 extern 声明；MixQuad、sigma、线性层、吸收/填充与哈希 API 全部逐字保留。

## 验证

- 独立 oracle（`tests/rva23/hash-09/oracle.c`）：从参考重新实现 MixQuad/sigma/线性层/16 轮驱动，300 组随机 32 字状态逐位一致。m8 版与 m2 版均通过。
- 完整 KAT 通过（5 参数）；配对测量含逐样本正确性与确定性公开输出校验。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| Eijen-256 | 2.586× | pass | 90 |
| Eijen-384 | 2.580× | pass | 90 |
| Eijen-512 | 2.596× | pass | 90 |
| Eijen-768 | 2.562× | pass | 90 |
| Eijen-1024 | 2.541× | pass | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`，AB/BA 交替。全部达到 2.5× 门槛，未达 3.5× target。

**被否定的版本**：m8 gather + m2/m8 vtype 切换版为 1.027–1.160×（below_target），已由 m2 双 bank 版取代。aarch64 同候选为 3.53×，其优势部分来自 RVV 缺失的 `eor3`/`xar` 三输入融合与 `ext` 廉价跨寄存器交换。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
