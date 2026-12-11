# CHIME（hash-26）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-26/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- CHIME 为海绵型置换哈希，状态 `p_state_t` = 6 组 × 4 个 uint64 lane（A0/A1/B0/B1/C0/C1，共 1536 bit）。CHIME-512 跑 15 轮、CHIME-1024 跑 20 轮，rate=448 bit（56 字节），基准消息恰为单块，端到端耗时由置换主导。
- **关键区分**：参考实现虽属 Keccak 类置换，但每组固定 4 lane（=256 bit），恰好映射 K3 VLEN=256（e64m1，vl=4）；所有旋转量为**常量**（29/31/13/7/5，非 Keccak-f[1600] 的 25 lane 各异 rho），chi 为逐 lane 布尔，分支交换 `rp_fwd/rp_rev` 是组间寄存器轮转。参考实现状态常驻内存、每条 `for i=0..3` 重新 load/store、shuffle 需 unpack/pack u32x4，访存与串行依赖主导。
- **RVV 落地**（`asm/chime.S` `pqf_chime_permute`）：6 组状态一次性载入向量寄存器，**全部轮次常驻寄存器**消除逐轮访存；shuffle 全用 e64 常量索引 `vrgather`，**无 vtype 切换**：`sh_0x4e(x)=gather(x,[1,0,3,2])`、`sh_0x39(x)=(x>>32)|(gather(x,[1,0,3,2])<<32)`（`<<32` 已丢弃高位，`&0xFFFFFFFF` 掩码冗余可省）、`pq_0x93=gather[3,0,1,2]`、`p128=gather[2,3,0,1]`。
- **深入优化（学习 aarch64 FEAT_SHA3 调度，不拘泥基础 RVV）**：aarch64 用 `BCAX`（a^(~b&c) 单指令 chi）、`XAR`（旋转+异或单指令）、`EOR3`（三输入异或）与**寄存器重命名展开**吸收分支轮转。K3 无这些融合指令，但用 zvbb 与调度逼近：
  - **zvbb `vror`**：`rol64(x,k)=vror(x,64-k)` 单指令替代 `vsll+vsrl+vor` 三指令；**zvbb `vandn`**：chi `a^(~b&c)=vxor(a,vandn(c,b))` 两指令替代 `vnot+vand+vxor` 三指令（并省去全 1 常量寄存器）。
  - **6 轮寄存器重命名展开**：`rp_fwd/rp_rev` 的组间轮转通过逐轮偏移改用不同物理寄存器吸收，**消除全部分支交换 vmv**；6 轮后映射回到恒等，余数轮（512 余 3、1024 余 2）复用同一重命名+ILP 轮体并按当前映射存储。
  - **解除依赖链**：把读原始状态的独立旋转/洗牌（3×vror、sh_0x39(C1)、pq_0x93、p128） hoist 到同一 ILP 阶段，再做依赖累加；两个独立 chi3 组交织为 6 路 `vandn` 再 6 路 `vxor`（CHI6），暴露指令级并行。K3 向量存在延迟停顿，ILP 重排实测有收益。
- 此前哈希普查把 CHIME 归入 Keccak 类（K3 不友好）；逐核核实纠正：其 4-lane 256-bit 组 + 常量旋转 + 寄存器常驻结构实为 RVV 友好。基础 RVV 落地 3.70×/3.49×，深入优化（zvbb + 重命名展开 + 解除依赖链）后 **2/2 target**。
- 完整 KAT 通过（2 参数），逐样本确定性公开输出校验通过。

汇编入口：[asm/chime.S](../../../../vendor/ngcc-opt-rva23/hash-26/asm/chime.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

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
| CHIME-1024 | 5.79× | 90 |
| CHIME-512 | 6.10× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
