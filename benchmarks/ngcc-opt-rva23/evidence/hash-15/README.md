# Litchi（hash-15）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-15/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- 热点为 `F1600_StatePermute`：16 轮，每轮 iota → chi → theta → pi，状态 25 个 64 位字。参考实现保留 **A[25] + B[25] 双缓冲**，每轮先整体复制 B=A，pi 再做 25 次移动。
- **此前 K3 尝试失败的原因**：对 C 施加 `always_inline` 得到 **0.82×（负收益）**——内联后双缓冲与 pi 移动仍在，编译器寄存器分配溢出。aarch64 的 3.13× 来自完全不同的变换，不是"把同一技巧做得更狠"。
- **本次改用 RVV 切片公式**（`asm/f1600.S`，由 `asm/gen_f1600.py` 生成）。关键结构观察：
  - **chi 按 stride-5 列组独立**：第 i 组的 5 个输入是字 i, 5+i, 10+i, 15+i, 20+i，5 个输出也只依赖这 5 个字。
  - **theta 按连续行组独立**：第 i 行是字 5i..5i+4。
  - 两者都落在**连续 5 字切片**上，故用 vl=5（e64 m2）处理，无需跨 lane 重排。
- **chi 布尔网络化简**：令 w0..w4 为列组 5 字，共享 6 个 AND 项（t23,t34,t01,t12,t04,t13），则
  `a0 = (t23 & (w0^w4)) ^ t04 ^ t34 ^ w1`、`a1 = (t13&w4) ^ t01 ^ w2`、`a2 = t12^w3`、`a3 = t23^w4`、`a4 = t34^w0`，共 17 条向量指令覆盖全部 25 字。
- **chi→theta 寄存器直传**：chi 的 5 个输出恰好就是 theta 的 5 个行输入，因此直接在寄存器中交接，**省掉整个内存往返**（每轮少 5 次 store + 5 次 load）。
- **theta**：`vredxor.vs` 求行 parity P 与旋转后 parity Q；广播用 `vrgather.vv` 对全零索引向量完成，**留在向量域**，避免 `vmv.x.s`/`vmv.v.x` 的标量↔向量往返延迟。旋转用 zvbb `vror.vv`（ROL 由 64−theta 的 ROR 实现）。
- **pi**：25 lane 单次 `vrgather.vv`，索引表生成期算出。严格遵守 K3 约束 **vd 不与 vs2 或 vs1 重叠**（否则 SIGILL）。
- 该轮结构下每轮约 60 条向量指令；微基准置换 **4.832×**（未做寄存器直传的版本为 3.869×）。

汇编入口：[asm/f1600.S](../../../../vendor/ngcc-opt-rva23/hash-15/asm/f1600.S)。配置声明的 ISA 要求：`v`、`zvbb`。

## 第二轮优化：消除 gather 开销（3.7× → 4.5×）

首版每轮约 485 cycles，其中 **pi 的单次 m8 `vrgather` 约 146 cycles、theta 的 10 次 m2 `vrgather` 广播约 150 cycles**，合计 61%。直接测量表明 K3 `vrgather` 成本随 LMUL 而非 vl 变化（m8≈146、m4≈43、m2≈15 cycles，见 [hash-30 证据](../hash-30/README.md)）。

- **theta 广播改用 `vmv`**：P 需要逐 lane 旋转，故 `vmv.x.s` 取标量后 `vmv.v.x` 广播；Q 只是标量异或，直接 `vmv.x.s` + `vxor.vx`，**连广播都不需要**。每行省掉 2 次 m2 gather。
- **pi 改为原地循环走法**：pi 的置换分解为**单个 24-循环加不动点 0**，故 `ld tmp, A[c0]` 后沿循环 `A[c_k] = A[c_{k+1}]`，最后写回 tmp——48 条标量访存、1 个临时寄存器，**取代 m8 gather 与两次 vtype 切换**。
- 置换微基准由 4.832× 升至 **6.159×**，端到端 8 个参数由 3.69–3.77× 升至 **4.50–4.63×**。

## 与 Laurus（hash-14）共用内核

Litchi 与 Laurus 的 `F1600_StatePermute` **功能完全相同**（RC 表、theta[5][5]、pi 公式一致，源码仅差尾部空白）；aarch64 侧两份 `asm/permutation.S` 经 `cmp` 验证**字节完全相同**。因此本内核同时服务 hash-14 与 hash-15，两份 overlay 的 `asm/f1600.S` 为同一文件。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| litchi_512 | [glue/litchi_512/litchi_512.c](../../../../vendor/ngcc-opt-rva23/hash-15/glue/litchi_512/litchi_512.c) |
| litchi_768 | [glue/litchi_768/litchi_768.c](../../../../vendor/ngcc-opt-rva23/hash-15/glue/litchi_768/litchi_768.c) |
| litchi_1024 | [glue/litchi_1024/litchi_1024.c](../../../../vendor/ngcc-opt-rva23/hash-15/glue/litchi_1024/litchi_1024.c) |
| litchi_xof | [glue/litchi_xof/litchi_xof.c](../../../../vendor/ngcc-opt-rva23/hash-15/glue/litchi_xof/litchi_xof.c) |

替换由 `tests/make_overlays.py` 从参考源码生成，**只替换 F1600_StatePermute 函数体**，sponge、填充、rate 常量与其余全部字节保持原样。

## 验证

- 独立微基准（`tests/rva23/hash-15/bench.c`）：200 个随机 25 字状态，RVV 内核与参考 F1600 逐位一致。
- 完整 KAT 通过（4 参数）；配对测量含逐样本正确性与确定性公开输出校验。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| litchi_512 | 4.631× | target | 90 |
| litchi_768 | 4.547× | target | 90 |
| litchi_1024 | 4.572× | target | 90 |
| litchi_xof | 4.506× | target | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`，AB/BA 交替。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
