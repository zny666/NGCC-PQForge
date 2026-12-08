# CHIME（hash-26）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-26/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- CHIME 为海绵型置换哈希，状态 `p_state_t` = 6 组 × 4 个 uint64 lane（A0/A1/B0/B1/C0/C1，共 1536 bit）。CHIME-512 跑 15 轮、CHIME-1024 跑 20 轮，rate=448 bit（56 字节），基准消息恰为单块，端到端耗时由置换主导。
- **关键区分**：参考实现虽属 Keccak 类置换，但每组固定 4 lane（=256 bit），且所有旋转量为**常量**（29/31/13/7/5），chi 为逐 lane 布尔运算，分支交换 `rp_fwd/rp_rev` 是组间寄存器轮转。这与每 lane 变量旋转的 Keccak-f[1600]（25 lane 各异 rho）不同：4-lane 组恰好映射 K3 的 VLEN=256（e64m1，vl=4），逐元素运算可整组向量化。
- **参考实现瓶颈**：状态常驻内存，`lin_m39` 每条 `for i=0..3` 语句都重新 load/store `s->A0[i]` 等，shuffle 还需 unpack/pack 到 u32x4，每轮数百次访存与串行依赖。
- **RVV 落地**（`asm/chime.S` `pqf_chime_permute`）：6 组状态一次性载入 v8–v13，**全部轮次常驻向量寄存器**，消除逐轮访存；所有 shuffle 用 e64 常量索引 `vrgather` 表达，**无 vtype 切换**：
  - `sh_0x4e(x) = vrgather(x, [1,0,3,2])`；
  - `sh_0x39(x) = (x>>32) | ((vrgather(x,[1,0,3,2]) & 0xFFFFFFFF)<<32)`；
  - `pq_0x93 = vrgather(x,[3,0,1,2])`、`p128_0x01 = vrgather(x,[2,3,0,1])`。
  - 常量旋转用 `vsll.vx`/`vsrl.vx`/`vor.vv`（移位量预置标量寄存器），chi3 用 `vxor`(~)/`vand`/`vxor` 9 指令覆盖 4 lane，分支轮转用 `vmv.v.v`。
- 此前哈希普查把 CHIME 归入 Keccak 类（K3 不友好）；逐核核实纠正：其 4-lane 256-bit 组 + 常量旋转 + 寄存器常驻结构实为 RVV 友好，落地后 2/2 达标（1024 target、512 pass）。
- 完整 KAT 通过（2 参数），逐样本确定性公开输出校验通过。

汇编入口：[asm/chime.S](../../../../vendor/ngcc-opt-rva23/hash-26/asm/chime.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件。置换核两参数共享，吸收/挤压与 rate/digest 按参数保留参考实现。

| 参数 | 接入源码 |
| --- | --- |
| CHIME-512 | [chime_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-26/chime_512_rvv.c) |
| CHIME-1024 | [chime_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-26/chime_1024_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CHIME-1024 | 3.70× | 90 |
| CHIME-512 | 3.49× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。