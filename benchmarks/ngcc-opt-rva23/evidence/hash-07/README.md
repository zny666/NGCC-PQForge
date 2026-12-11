# Dragon（hash-07）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-07/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Dragon 为 25 字（5×5 uint64）ARX 置换哈希，16 轮，每轮 phi 含 10 次 Update（5 对角 + 5 行），Update 为 5 字串行 ARX（rotl 1/10/24/33/49）。perf 剖面：**Update 占 84.7%**。
- **标量寄存器驻留内联**（借鉴 aarch64，非向量化）：把 `Update`/`phi` 标记 `static inline __attribute__((always_inline))`，让 gcc -O2 将 16 轮 ARX 内联展开、状态驻留寄存器，消除每 Update 的函数调用与 5 字 load/store 往返。旋转由 zbb `ror` 单指令完成（编译器自动选用）。
- 此前尝试 RVV 按列向量化（vl=5）仅 1.29×（串行 ARX 链延迟 + 重排开销）；标量寄存器驻留内联反而达 4.78–5.39×（3/3 target），印证此类短 lane 串行 ARX 在 K3 上标量更优。
- 完整 KAT 通过（3 参数）。

汇编入口：[asm/dragon.S](../../../../vendor/ngcc-opt-rva23/hash-07/asm/dragon.S)（占位单元，优化主体为 C 级 always_inline）。配置声明的 ISA 要求：`v`、`zbb`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| Dragon-512<br>Dragon-768<br>Dragon-1024 | [dragon_inline.c](../../../../vendor/ngcc-opt-rva23/hash-07/dragon_inline.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Dragon-512 | 5.04× | 15 |
| Dragon-768 | 5.39× | 15 |
| Dragon-1024 | 4.78× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
