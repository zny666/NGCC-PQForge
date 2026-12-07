# 本机 AArch64 汇编优化

优化范围为 119 个候选、589 个已登记参数模块。目标机器为 Apple M4 Pro；当前调优最多并行 4 个原生任务，单次构建 `jobs=1`，单线程采样。基线源码、基线模块与已经发布的参考数据保持原样。

每个候选的目录组织为：

```text
vendor/ngcc-opt-aarch64/<候选 ID>/
  asm/                  # 真正参与热点计算的预处理汇编 .S
  implementation.json   # 参数、ISA 要求、源文件替换、C 桥接与包含路径
  *.c / *.h             # 必要的桥接和算法组织
```

共享汇编逻辑可放在 `_shared/` 的 `.inc` 中，由各候选 `asm/*.S` 包含。来源快照中的既有 NEON 文件保留原始摘要；新优化文件由独立构建记录保存源码、包含文件、配置、编译命令与模块摘要。工作目录中的 Make 规则增加覆盖钩子，参考源码目录不承载编译或改写产物。

`implementation.json` 接受 `parameters`、`assembly`、`required_features`，以及 `default`/逐参数 `overrides`。每项覆盖通过 `replace` 指定原始源文件后缀与替换源，通过 `add` 添加桥接，通过 `include_dirs` 与 `defines` 设置包含路径与参数宏。所有路径相对候选优化目录，替换后缀必须唯一匹配。模块保持原有 NGCC API，后端身份明确记录为 `AArch64_Assembly`。

```sh
python3 tools/arm_optimization.py build --id kem-35 \
  --work /tmp/pqforge-arm-work/kem-35 \
  --output /tmp/pqforge-arm-build --jobs 1
```

CMake 选择文件中的 `backends: ["asm"]` 接入已经存在且覆盖对应参数的汇编实现；可与 `reference` 同时选择。CMake 将两者分别构建到 `asm-modules/` 和 `modules/`，安装到各自目录。`performance.py selected --backend asm` 可采集实际构建的汇编模块。

验收按同一参数、同一接口、同一确定性输入测量。KEM 的端到端时间为密钥生成、封装、解封装操作之和；签名为密钥生成、签名、验签之和；KEX 使用 `complete_protocol`，避免重复累加各轮；哈希使用原有 56 字节消息的 API 时间。逐操作加速比同时保存。及格目标为端到端 2.5×，期望目标为 3.5×。

比较工具交替运行基线与优化模块，记录墙钟和进程 CPU 时间、原始样本、确定性公开输出校验值及模块摘要。多任务并行的数据标为探索结果。候选实现稳定后，协调停止其他优化测试与构建，用串行确认及完整 KAT 决定是否达到归档目标。正式确认入口如下。

长耗时算法按组件推进：先固定单个热点的输入和对照实现，做小范围正确性
检查及微基准；充分优化各组件后合并，再运行完整 KAT、协议检查和端到端
性能测量。组件源码及验证入口放在候选目录，数据在工作区外缓存保存，明确组件规模、
样本、重复次数、实际模块摘要和整体验收状态。

```sh
python3 tools/benchmark_arm_optimization.py \
  --runner /path/to/pqforge-ngcc \
  --baseline /path/to/frozen-baseline-modules \
  --optimized /tmp/pqforge-arm-build/modules \
  --build-report /tmp/pqforge-arm-build/kem-35.build.json \
  --harness /path/to/ngcc_kat \
  --output /tmp/pqforge-arm-confirmation \
  --samples 30 --batches 3 --workers 1 --qualify
```

`--skip-kat` 或未指定 `--qualify` 的测量均不能作为达标归档依据。零耗时、参数身份不符、确定性输出不符或 KAT 失败均保留为明确状态。原有 5 个排除项与 4 个官方受限项单独登记，不能记为优化达标；它们需要独立的功能与可测量性处理。

亚微秒哈希可指定 `--hash-repetitions 512`，在一次计时区间内重复调用同一个 `pqf_ngcc_hash` 接口，再按调用次数归一化。这能摊薄墙钟读数开销及 42 ns 时间粒度，同时提高 1 μs 粒度 CPU 计时的分辨能力。基线和优化实现使用相同重复次数、消息和接口；默认重复次数仍为 1。原始 JSON 同时记录批次总墙钟、总 CPU 时间、每次调用时间及重复次数，比较工具校验归一化关系和双方策略。KAT、消息篡改检查与确定性输出校验保持完整。多参数汇总保留重复次数，便于按测试条件解读结果。

完整测试脚本、日志、原始样本、生成的 KAT 和二进制留在仓库外缓存。归档将保存优化源码、配置、测试数据、摘要与逐参数达标状态，正式参考表继续使用原有数据源。

本机工作目录统一放在 `/Users/bytedance/Library/Caches/pqforge-arm-optimization/`。每次构建保存按源码摘要寻址的源码快照和模块文件，后续调优可以继续修改工作树。归档工具从构建快照取回对应源码，并校验二进制、测量运行器、KAT 工具和原始数据摘要；额外差分检查及日志用 `--supplement` 纳入同一归档。

```sh
python3 tools/archive_arm_optimization.py \
  --evidence /path/to/paired-results \
  --output /path/to/archive \
  --supplement /path/to/differential-results.json \
  --supplement /path/to/differential-test.py
```

归档输出包括 `evidence.tar.gz`、文件清单和摘要回执，保存在工作区外缓存。仓库仅发布当前采用源码、最终性能 CSV、展示表与必要说明；未采纳尝试、重复源码和系统头文件、前序整包归档及中间验证记录留在工作区外。`arm_optimization_coverage.py` 可在缓存中将测量状态映射回全部候选与参数。

114 个采用实现的说明按 `benchmarks/ngcc-opt-aarch64/evidence/<候选 ID>/README.md` 发布，内容包括实际优化方法、逐参数接入源码、性能入口及已有采用记录的验证范围。算法目录仅保留 README，性能统计统一由最终 CSV 保存，完整样本和机器可读运行记录保存在工作区外缓存。每算法目录总文件大小最多 100 KB（100,000 字节），发布前执行 `python3 tools/check_evidence_size.py`。

局部优化可独立采纳。组件在相同输入和构建条件下取得稳定实测提升，并通过正确性、边界、ABI 和独立构建验证，即可保留；完整流程收益无需达到原有提升门槛。完整流程仍须实测，组件收益、完整流程变化和采纳依据分别记录。若完整流程出现退化，明确报告幅度并继续检查组合和调用成本。局部收益不写成算法整体加速，也不与不同轮次的收益相加。

Aigis-Sig+ 的 Sig2、Sig3 通过完整作者 KAT 与实际主树验证，采用 NEON 四路 SM3 数据转置。参数覆盖完整复制 `default` 的替换和包含路径，再切换 `auxfunc.c`、`drng.c` 到对应桥接；构建器按参数选择覆盖项，不合并 `default`。Sig1 使用原有桥接。国内团队后续优化的优先级与依据见 [优化筛选](domestic-optimization-screening.md)。

NEV-AKE 的九组参数采用八路 NEON 正逆 NTT，沿用其原始变换表并保留逆变换差值截断。完整协议按 `complete_protocol` 直接计时，各阶段分别统计。作者 KAT、双方协议消息与内部状态、随机数状态、页边界、ABI 和实际主树依赖闭包验证通过，完整协议均值下降 8.69%–15.74%。
