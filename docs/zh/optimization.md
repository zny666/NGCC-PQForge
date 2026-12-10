# 优化接入与平台约束

[English](../en/optimization.md) · [文档目录](../README.md) · [贡献与维护](update-rule.md)

架构优化覆盖复用 `vendor/ngcc/` 的参数、公共算法和适配接口。最终采用源码放在 `vendor/ngcc-opt-<target>/<id>/`，逐参数性能和实际验证范围放在对应 `benchmarks/`。本页说明接入方法与可复用的平台经验，算法收益见各算法 evidence。

## 覆盖清单与构建

```text
vendor/ngcc-opt-<target>/<id>/
  implementation.json
  asm/*.S
  *.c / *.h / *.inc
```

清单包含 `parameters`、`assembly`、`required_features` 和逐参数 `overrides`。`replace` 按唯一源文件后缀替换，`add` 添加桥接，`include_dirs` 和 `defines` 设置包含路径及参数宏；路径相对候选优化目录。构建器为每个参数选择一份完整配置，优先使用对应覆盖项，否则使用 `default`；每项包含该参数所需的全部替换和编译设置。RVA23 还可指定 `march` 和 `mtune`。

参考源码保留来源摘要；构建器在隔离工作目录中应用覆盖，记录源码快照、实际编译选项、模块摘要与后端身份。CMake 选择 `asm` 后，将优化模块构建到 `asm-modules/`，参考模块保留在 `modules/`，见 [构建](build.md)。

```sh
# 在 AArch64 主机运行
python3 tools/arm_optimization.py build --id kem-35 \
  --work /path/to/cache/arm-work/kem-35 \
  --output /path/to/cache/arm-build --jobs 1

# 在 RISC-V 主机运行
python3 tools/rva23_optimization.py build --id kem-01 \
  --work /path/to/cache/rva23-work/kem-01 \
  --output /path/to/cache/rva23-build --jobs 1
```

两个构建器要求对应原生主机。每次测量绑定当时的模块和源码快照；后续修改重新构建、测量并生成对应记录。

## 配对测量与采用

双方使用同参数、同 API 和相同确定性输入，交替测量 Wall 与 Process CPU 时间，记录样本、预热、重复调用数和公开输出摘要。KEM/签名完整流程为各必要操作之和，KEX 直接使用 `complete_protocol`，哈希使用完整 API。组件与完整流程收益分开记录。

长耗时算法先检查组件、边界和别名，再集成并测完整流程。正式单线程确认应协调其他计算负载。当前本机调优最多同时运行 4 个原生任务，串行构建使用 `jobs=1`；并行条件、绑核和频率须按实际测量记录。

以下 `--qualify` 入口使用工具原有的 2.5× 达标、3.5× 目标标准，认证结果按串行确认和完整 KAT 生成。局部优化可独立采用，采用说明记录实际完整流程变化、参数覆盖和已执行的验证。

```sh
python3 tools/benchmark_arm_optimization.py \
  --runner /path/to/pqforge-ngcc \
  --baseline /path/to/baseline-modules \
  --optimized /path/to/optimized-modules \
  --build-report /path/to/build.json \
  --harness /path/to/ngcc_kat \
  --output /path/to/cache/arm-confirmation \
  --samples 30 --batches 3 --workers 1 --qualify

python3 tools/benchmark_rva23_optimization.py \
  --runner /path/to/pqforge-ngcc \
  --baseline /path/to/baseline-modules \
  --optimized /path/to/optimized-modules \
  --build-report /path/to/build.json \
  --harness /path/to/ngcc_kat \
  --output /path/to/cache/rva23-confirmation \
  --samples 30 --batches 3 --workers 1 --cpu 2 --qualify
```

亚微秒哈希可指定 `--hash-repetitions`，在同一计时区间重复 API 调用后归一化，双方保持相同消息和调用数。原始批次耗时与归一化关系均须保存。排除、受限、零耗时、KAT 失败和输出不符保留各自状态。

完整源码快照、模块、KAT、测试驱动与日志留在工作区外缓存。`archive_arm_optimization.py` 和 `archive_rva23_optimization.py` 绑定这些材料，可用 `--supplement` 添加差分结果。仓库发布当前采用源码、最终 CSV 和每算法不超过 100,000 字节的 README，详见 [性能发布](performance-collection.md)。

## AArch64

Apple M4 Pro 的采集使用本机 Clang。分别检查并声明 NEON 与 AES/SHA 等密码扩展的支持情况。未来 SVE/SVE2 实现须明确所需 ISA 和向量长度。

macOS 不支持本工具的硬绑核请求；已发布数据未固定核心、温度和频率。Wall 与 CPU 时间及估算 cycles 分别解读。对短操作使用批量计时，以减小计时器粒度和函数调用开销对结果的影响。

## RVA23 与 K3

SpacemiT K3 实测为 RVA23U64 子集、VLEN=256，缺 Zacas、Zabha、Zicclsm。发布记录须包含实际 ISA 字符串和差异清单。RVV 循环优先使用 `vsetvli` 适应 VLEN；依赖固定 VLEN 的内核须显式说明。

K3 确认测量使用 cpu2、2.2 GHz 定频、原生工具链和独立进程，并核验无其他计算负载。`march` 保留板端 GCC 默认值及厂商向量长度配置，再追加已验证的密码扩展；`mtune` 保留厂商调优。手工精简 ISA 字符串曾明显损失性能。

以下经验来自现有板端检查，使用其他芯片或工具链时须重新核对：

1. **向量密码编码**：zvkned 的正式 AES 编码可用；K3 的 SM3/SHA2 使用草案编码，工具链发射的正式编码可能触发 SIGILL。使用已验证的编码或实现，并记录对应的扩展版本。
2. **寄存器重叠**：`vrgather.vv` 的 `vd==vs2` 重叠被禁止，目的寄存器须独立。该错误曾被误判为 AES 指令不可用。
3. **窄化编码与 vtype**：板端 binutils 的 `vnsrl.wx` 存在编码/行为问题，已验证替代是 `vnclip.wx`。EMUL=2 的源组须从偶数寄存器开始；32→16 窄化须先设置 e16。仅在值落入 int16 范围时，裁剪与截断等价。
4. **DRNG 副本**：多个 `drng.c` 有独立 static SM3 压缩函数，优化辅助原语时须检查所有实际调用副本。
5. **剖面与时钟**：现有 perf/gprof 对 dlopen 模块的符号归因不可靠，可记录 SIGPROF 的 PC、进程映射后离线符号化。板端 `clock_gettime` 无 vDSO 加速，高频计时插桩会淹没热点，应使用批量计时或 PC 采样。
6. **整数截断语义**：参考 Karatsuba 的 `barrett_reduce(int16_t)` 会先截断再归约，SEW=32 实现必须复现该截断点。
7. **吞吐与布局**：K3 标量核能有效利用高指令并行度，状态并行向量化的 Keccak 和 FFT 未必改善整流程；索引 gather/scatter 也可能抵消收益。连续块运算和串行依赖链需分别实测。
8. **外联助手成本**：GCC 已能内联并向量化的简单循环，改为外联 RVV 助手可能退化；应优先检查算法组织与真实调用成本。
9. **旋转立即数**：已验证 `vror.vi` 支持 e64 的 0–63 立即数。当前工具链不支持相应六位 `vrol.vi`，左旋 n 可用右旋 `(64-n)%64` 表达。
10. **远程执行**：板端长任务应持久化进程和日志，避免 SSH 断开造成样本丢失。恢复时核对完整样本与模块摘要。
11. **CDF 表扫描 RVV 化**：高斯采样的常数时间 CDF 扫描 `r=count(CDT[i]<rand)`（128-bit HI:LO 表）可用 e64m8 vmsltu.vx（lt_hi）+vmseq.vx（eq_hi）+vmsltu.vx（lt_lo）+vmand/vmor 组合 128-bit 比较 + vcpop.m 计数，替代逐项借位减法循环。sign-08 DARTS 据此 1.83→3.06×。
12. **CBD 采样无分支 popcount**：Kyber CBD（eta=6）逐比特 get_bit 累加可改 3 字节块（24-bit=2 系数）+ cpop（zbb）算 popcount(low6)-popcount(high6)，无分支；避免 bit-reservoir 循环的分支预测失败（曾致退化）。kem-08 BW_KEM 据此 1.73→2.45×。

平台实际收益与验证范围见 [RVA23 结果](../../benchmarks/ngcc-opt-rva23/README.md)，单个算法方法见对应 evidence。平台探针记录指令可用性，组件测量记录局部耗时，完整流程收益通过对应 API 的端到端配对测量确认。


## 资源用量与输出尺寸

评估优化实现时，可以结合 [内存与尺寸合并表](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv)
查看两侧堆工作空间、进程存活堆、栈水位、原生 RSS 和实际输出长度。
表格按模块路径对齐配置，差值基于完整配对；采集和验证规则见 [内存说明](memory-collection.md)。
