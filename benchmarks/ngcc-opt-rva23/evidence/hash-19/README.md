# MoFang（hash-19）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-19/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

热点为 3×3×64 位状态上的 16 轮分组密码：`SubBytes`（3 输入布尔 S 盒）→ `MixColumns`（行异或 + `mul_row`）→ `ShiftRows`（逐字旋转）→ `AddM_Key`，外加每轮的密钥扩展。参考实现全程用 `uint64_t[3][3]` 数组与 `tmp[3][3]` 中转，K3 上每轮约 1059–1160 cycles，严重受访存与依赖停顿拖累（同算法在 Apple M4 上参考仅约 1687 cycles 总计，宽乱序核掩盖了这些停顿）。

### 关键结构观察

- **DBL 的两个实例共享完全相同的密钥**：`MoFang_BC_2_DBL` 两次 `encrypt2` 传入相同的 `in_h`/`in_m[0]`/`in_m[1]`，初始状态也相同，仅 `state[2][2] ^= 1`。因此**一套标量密钥调度即可服务两个实例**，参考却算了两遍。
- **ShiftRows 只旋转、不置换**（`state[i][j] = rotl(state[i][j], rhoy[i][j])`），故状态无需任何跨 lane 重排。
- **密钥置换可折叠进存储偏移**：`new[d] = old[src[d]]` 是固定置换，按目标顺序装载即免掉全部移动。

### 实现（`asm/mofang.S`，由 `asm/gen_mofang.py` 生成）

- **DBL 配对**：两个 3×3 状态作为 **9 个 e64 m1 向量的两条 lane**（lane0=g 实例，lane1=h 实例，`vmv.v.x` 广播后对 `[2][2]` 用 `vmv.s.x`+`vslide1up.vx` 注入差 1）。全部状态运算逐元素，**零跨 lane 操作、零 vrgather**。
- **刻意避开 m8**：K3 上 m8 `vrgather.vv` 实测约 146 cycles/op（m4 约 43、m2 约 15；成本随 LMUL 而非 vl 变化）（见 hash-30 证据），而 m1 无此问题——K3 CHIME（hash-26）已用同风格拿到 4.87–5.28×。
- **S 盒**：`out0=(in1&in2)^in0; out1=(out0&in2)^in1; out2=(out0|out1)^in2`，顺序原地，每行 6 条向量指令（`vand`/`vxor`/`vor`），1 个临时寄存器。
- **MixColumns**：3 个列异或（6 条）+ `mul_row` 的 `[t0,t1,t2]→[t2,t2^t0,t1]`（1 条异或 + 寄存器角色重命名）+ 9 条行异或 = 16 条。
- **ShiftRows**：zvbb `vror.vi`，旋转量 `(64−rhoy)%64`，0 旋转跳过，每轮 8 条。
- **密钥调度标量驻留栈**：k0/k1/k2 各 9 字存栈帧，每轮按目标顺序装载、`rori` 旋转、按自然顺序存回，置换零移动。**旋转量按目标索引而非源索引**（`k[i][j]=rotl(old[src],rhok[i][j])`）——先 Sbox 行 0 并写回，再按置换顺序重装载后旋转。
- **DM 单状态内核**：`encrypt1` 只有 2 套密钥、单 lane（vl=1），其余结构相同，共用同一生成器。
- **吸收重写（ISA 中立，取自 aarch64）**：免 malloc/memset/free 整个填充缓冲，完整块直接从输入吸收，末尾不足块用 144 字节栈缓冲；小端下用一次 `memcpy` 装载密钥，取代参考的 **144 次逐字节移位或**。

汇编入口：[asm/mofang.S](../../../../vendor/ngcc-opt-rva23/hash-19/asm/mofang.S)。配置声明的 ISA 要求：`v`、`zvbb`、`zbb`。

## 第二轮优化：DM 密钥全驻留 GPR（6.8–7.5× → 8.7–10.4×）

首版 DM 内核把 k0/k1 放在栈上，每轮 **78 次密钥访存**（两次 expand 各 9 ld + 3 sd + 9 ld + 9 sd，加上 kk 的 18 ld）。`encrypt1` 只有两套 9 字密钥 = **18 个寄存器**，而状态在向量寄存器里，GPR 完全空得出来：

- k0 → s0–s8，k1 → s9/s10/s11/a0–a5，整个置换期间**零密钥访存**（仅每轮一次 ct 常量装载）。
- 置换按**循环分解原地走**，旋转量按目标索引；`rori` 与 `mv` 混合（旋转量为 0 时退化成 mv）。
- 不动点（index 0）单独旋转——首版漏了这一步导致 oracle 失败，已修正。
- kk 直接 `xor` 两个寄存器后 `vxor.vx`，省掉 18 次装载。

DBL 有 3 套密钥 = 27 字，加上 S 盒与循环临时寄存器会超出 28 个可用 GPR，故保持栈版本（其 12.0–12.7× 已很高）。

## 参数与接入源码

| 参数 | 内核 | 接入源码 |
| --- | --- | --- |
| MoFang-256<br>MoFang-512<br>MoFang-256-XOF | `pqf_mofang_dm`（vl=1） | [glue/MoFang-256](../../../../vendor/ngcc-opt-rva23/hash-19/glue/MoFang-256/CryptHash_AlgorithmInstance.c) 等 |
| MoFang-768<br>MoFang-1024<br>MoFang-768-XOF | `pqf_mofang_dbl`（vl=2 配对） | [glue/MoFang-768](../../../../vendor/ngcc-opt-rva23/hash-19/glue/MoFang-768/CryptHash_AlgorithmInstance.c) 等 |

替换由 `tests/make_overlays.py` 生成：拼接 aarch64 的 `hash_MDP`/`hash_MDPH` 吸收重写，并把 `MoFang_BC_1_DM` / `MoFang_BC_2_DBL` 的函数体换成内核调用。S 盒、MixColumns、ShiftRows、密钥表、`ct` 常量与输出顺序均保持参考语义。

## 验证

- 独立 oracle（`tests/rva23/hash-19/oracle.c`）：从已发布 `encrypt2`/`MessageExpansion2`/`MoFang_BC_2_DBL` 重新推导参考，300 组随机配对状态逐位一致。
- 独立 oracle（`tests/rva23/hash-19/oracle_dm.c`）：同法覆盖 `encrypt1`/`MessageExpansion1`，300 组随机状态逐位一致。
- 完整 KAT 通过（6 参数）；配对测量含逐样本正确性与确定性公开输出校验。
- 开发中定位并修正两处缺陷：`mul_row` 的 `t2^t0` 曾误写为 `t0^t1`（零密钥单轮测试暴露仅第 1 列出错）；密钥旋转曾按源索引而非目标索引。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| MoFang-256 | 10.378× | target | 90 |
| MoFang-512 | 9.580× | target | 90 |
| MoFang-256-XOF | 8.859× | target | 90 |
| MoFang-768 | 12.705× | target | 90 |
| MoFang-1024 | 12.159× | target | 90 |
| MoFang-768-XOF | 10.009× | target | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`，AB/BA 交替。

**分步收益归因**：仅移植吸收重写（免 malloc + memcpy 装载）时只有 1.01–1.03×——gcc 已把逐字节装载优化得很好，密码本体才是瓶颈。加入配对/单状态内核后跃升至 6.8–12.7×。DBL 高于 DM，因为一套密钥调度服务两个实例。aarch64 同候选为 3.18–6.50×，K3 收益更大，原因是 K3 参考受访存停顿拖累更重。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
