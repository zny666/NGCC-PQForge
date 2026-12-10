# Iphe（hash-12）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-12/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- 热点为 `CryptHash_AlgorithmInstance_permutation`：5 轮 × 5 阶段共 25 个阶段，每阶段对 32 个 64 位字做常量注入、递归归约 `S(x,k)`、常量乘、`rotl64` 与偶奇转置。参考实现另含逐位 `load_final_word`（每字 64 次位循环）与逐字节 `reverse8`。
- **方法移植自 aarch64 已冻结的纯标量实现**（`required_features: []`，汇编中无任何向量寄存器）。该候选在 aarch64 上的收益并非来自 NEON，而是标量调度，因此可直接搬到 K3——K3 标量约 3.75 IPC，向量约 1 op/cycle，标量正是强项。
- **全展开 + 常量折叠**（`asm/iphe.S`，由 `asm/gen_iphe.py` 生成）：25 个阶段的组索引 `l`、目标字号 `j/2+(j%2)*16`、旋转量 `(7*j%32)+16`、乘数 `{3,5,9,17,…}` 全部在生成期解析，运行期无索引算术、无递归分支、无 `y[]→x[]` 复制。
- **乒乓缓冲**：源与目标在调用者 256 字节状态和一个 256 字节栈帧之间交替，每阶段末交换指针（3 条指令）替代 32 字回拷；25 阶段为奇数，结束时仅在结果位于临时缓冲时回拷一次。
- **归约树**：`S(x,k)` 的 ADD/XOR 由 `(k/2)&10` 决定，展开为平衡树，后序求值即时释放寄存器（峰值 6/8 个临时寄存器）。
- **指令映射**：`add x,x,x,lsl #k` → zba `sh1add/sh2add/sh3add`（k≤3，单指令）；更大乘数用 `slli+add`；`ror #imm` → zbb `rori`。
- **absorb 向量化**：`pqf_iphe_absorb` 用 zvbb `vbrev8`（e8）一次处理整段消息字节。逐字节位反转 + 小端装载等价于对字节数组整体 `vbrev8` 后按字节异或，故 count≤23 字（184 字节）只需 `vle8/vbrev8/vle8/vxor/vse8` 5 条向量指令，取代参考的逐位循环。K3 无 zbkb，标量 `brev8` 不可用，已实测确认。
- **填充重构**：保留 MSB-first 线序字节到 384 字节零缓冲，掩去末字节未用低位、置首个填充位，再按字吸收；末端填充位直接异或最后一个 rate 字的第 63 位。填充门槛、块数、仅容量区前馈与摘要顺序不变。

汇编入口：[asm/iphe.S](../../../../vendor/ngcc-opt-rva23/hash-12/asm/iphe.S)。配置声明的 ISA 要求：`v`、`zvbb`、`zbb`、`zba`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| Iphe-512<br>Iphe-768<br>Iphe-1024 | [iphe_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-12/iphe_rvv.c) |

三个参数的参考 `CryptHash_AlgorithmInstance.c` 字节相同，故共用一份替换源码；`DIGEST_BIT_LENGTH` 仍由各参数自己的头文件提供。

## 验证

- 独立 oracle（`tests/rva23/hash-12/oracle.c`）：置换对 0..5 全部轮数 × 400 随机状态、`pqf_iphe` × 200 状态、非法轮数 6..11 不动状态；absorb 对 0..23 全部字数 × 300 随机状态、非法字数 24..29 不动状态。全部通过。
- 差分（`tests/rva23/hash-12/differential.c`）：3 参数 × 150 个消息位长 = 450 次逐位一致，含空输入、非字节对齐位长、rate 边界（rate−2/rate−1/rate/rate+1）、双填充块边界与多块消息；另检查末字节未用低位注入 junk 后摘要不变（填充位无泄漏）。
- 完整 KAT 通过（3 参数）。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| Iphe-512 | 10.363× | target | 90 |
| Iphe-768 | 9.041× | target | 90 |
| Iphe-1024 | 8.983× | target | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`，AB/BA 交替。组件级：12 轮置换微基准相对参考 13.6×（同口径独立重实现）。aarch64 同方法确认值为 9.42×/9.12×/8.54×，K3 移植后收益相当。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
