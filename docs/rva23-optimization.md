# 本机 RISC-V（RVA23 目标）汇编优化

优化范围为 119 个候选、589 个已登记参数模块。实测目标机器为 SpacemiT K3（RVA23U64 子集：rv64gcv + zvbb/zvbc/zvkb/zvkg/zvkned/zvknha/zvknhb 等，VLEN=256，**无 Zacas/Zabha/Zicclsm**）；构建与测量在板上原生进行（仓库禁止参考/汇编模块交叉编译）。基线源码、基线模块与已经发布的参考数据（`benchmarks/data/rva23/`）保持原样。

每个候选的目录组织为：

```text
vendor/ngcc-opt-rva23/<候选 ID>/
  asm/                  # 真正参与热点计算的预处理汇编 .S（RVV）
  implementation.json   # 参数、ISA 要求、march、源文件替换、C 桥接与包含路径
  *.c / *.h             # 必要的桥接和算法组织
```

共享汇编逻辑可放在 `_shared/` 的 `.inc` 中，由各候选 `asm/*.S` 包含。来源快照中的既有参考文件保留原始摘要（upstream.json 钉住，不得改写）；新优化文件由独立构建记录保存源码、包含文件、配置、编译命令与模块摘要。工作目录中的 Make 规则增加覆盖钩子，参考源码目录不承载编译或改写产物。

`implementation.json` 接受 `parameters`、`assembly`、`required_features`、可选 `march`/`mtune`，以及 `default`/逐参数 `overrides`。**默认 march 取板端 gcc 的配置默认值（`gcc -###` 探测，含 zvl256b 等厂商扩展）再追加 zvbc/zvkb/zvkg/zvkned/zvknha/zvknhb，默认 mtune 保留厂商调优（spacemit-x100）**——实测教训：手写精简 march 丢掉 zvl256b/调优会使 AES 生成路径慢 2 倍。请求的扩展必须在主机 ISA 字符串中存在。每项覆盖通过 `replace` 指定原始源文件后缀与替换源，通过 `add` 添加桥接，通过 `include_dirs` 与 `defines` 设置包含路径与参数宏。所有路径相对候选优化目录，替换后缀必须唯一匹配。模块保持原有 NGCC API，后端身份明确记录为 `RVA23_Assembly`。

RVV 内核约定：优先写 VLEN 无关代码（`vsetvli` 驱动循环）；必须假设 VLEN=256 处在实现目录 README 与证据中显式声明。不得依赖 Zacas/Zabha。可伸缩向量模型下同一 .S 应在 VLEN 128/256/512 下功能正确（QEMU zhijiang 矩阵交叉验证可选，K3 实测为准）。

```sh
python3 tools/rva23_optimization.py build --id kem-01 \
  --work /tmp/pqforge-rva23-work/kem-01 \
  --output /tmp/pqforge-rva23-build --jobs 8
```

CMake 选择文件中的 `backends: ["asm"]` 接入已经存在且覆盖对应参数的汇编实现；可与 `reference` 同时选择。CMake 按架构分发构建工具（rva23 → `rva23_optimization.py`），将两者分别构建到 `asm-modules/` 和 `modules/`。`performance.py selected --backend asm` 可采集实际构建的汇编模块。

验收按同一参数、同一接口、同一确定性输入测量。KEM 的端到端时间为密钥生成、封装、解封装操作之和；签名为密钥生成、签名、验签之和；KEX 使用 `complete_protocol`；哈希使用原有 56 字节消息的 API 时间。逐操作加速比同时保存。及格目标为端到端 2.5×，期望目标为 3.5×。

比较工具交替运行基线与优化模块（AB/BA 批次交替），记录墙钟和进程 CPU 时间、原始样本、确定性公开输出校验值及模块摘要。K3 测量纪律：`--cpu 2` 严格绑核、测前核验 2.2GHz 定频、每变体独立进程、确认运行期间板上无其他计算负载。多任务并行的数据标为探索结果。候选实现稳定后，协调停止其他优化测试与构建，用串行确认及完整 KAT 决定是否达到归档目标。正式确认入口如下。

长耗时算法按组件推进：先固定单个热点的输入和对照实现，做小范围正确性检查及微基准；充分优化各组件后合并，再运行完整 KAT、协议检查和端到端性能测量。组件源码及验证入口放在候选目录，数据按 `benchmarks/ngcc-opt-rva23/components/<候选 ID>/` 保存。

```sh
python3 tools/benchmark_rva23_optimization.py \
  --runner /path/to/pqforge-ngcc \
  --baseline /path/to/frozen-baseline-modules \
  --optimized /tmp/pqforge-rva23-build/modules \
  --build-report /tmp/pqforge-rva23-build/kem-01.build.json \
  --harness /path/to/ngcc_kat \
  --output /tmp/pqforge-rva23-confirmation \
  --samples 30 --batches 3 --workers 1 --cpu 2 --qualify
```

`--skip-kat` 或未指定 `--qualify` 的测量均不能作为达标归档依据。零耗时、参数身份不符、确定性输出不符或 KAT 失败均保留为明确状态。原有 5 个排除项与 4 个官方受限项单独登记，不能记为优化达标。基线模块身份对照 `benchmarks/data/rva23/performance.json` 的已发布参考记录（K3 实测哈希）。

亚微秒哈希可指定 `--hash-repetitions 512` 摊薄计时开销（K3 `CLOCK_MONOTONIC_RAW` 分辨率 1 ns）。基线和优化实现使用相同重复次数、消息和接口。KAT、消息篡改检查与确定性输出校验保持完整。

归档使用 `tools/archive_rva23_optimization.py --evidence <确认目录> --output <新目录>`，产物含逐成员 SHA-256 清单、可复现 tar.gz（规范化元数据）、源码快照、基线/优化模块二进制与完整 KAT 生成向量。**仓库内每算法证据目录 ≤100KB**：`benchmarks/ngcc-opt-rva23/evidence/<算法>/` 仅保留 README/RESULT（含完整包 sha256 与缓存位置）、配对统计 comparison.csv、裁剪后的 results.json（摘要+KAT 状态+收据哈希）、plan.json 与 archive.json；完整 evidence.tar.gz 与 manifest.json 存放工作区外缓存（宿主机 `~/pqforge-evidence-cache/rva23/<算法>/` 与板卡归档目录）。汇总入 `benchmarks/ngcc-opt-rva23/comparison.csv`（backend=RVA23_Assembly）。