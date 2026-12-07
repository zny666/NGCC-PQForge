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

长耗时算法按组件推进：先固定单个热点的输入和对照实现，做小范围正确性检查及微基准；充分优化各组件后合并，再运行完整 KAT、协议检查和端到端性能测量。组件源码及验证入口放在候选目录，中间数据保存在工作区外缓存。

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

归档工具 `tools/archive_rva23_optimization.py --evidence <确认目录> --output <工作区外缓存目录>` 用于保存本地验证材料。源码快照、模块二进制、完整 KAT 生成向量、日志、未采纳尝试和前序归档均留在工作区外。仓库发布当前采用源码、最终 `comparison.csv`（backend=RVA23_Assembly）与必要的环境和验证说明；展示表使用 `tools/generate_optimized_comparison.py` 生成。

采用实现的精简证据可放在 `benchmarks/ngcc-opt-rva23/evidence/<候选 ID>/`，每算法目录总文件大小最多 100 KB（100,000 字节），所有参数和子目录合并计算。发布前执行 `python3 tools/check_evidence_size.py`，完整验证材料仍在工作区外缓存。

## K3 实测 quirks（2026-12-06，重要资产）

1. **向量密码编码分扩展区别对待**：
   - **zvkned（AES）：ratified 编码可用**。`vaesz.vs/vaesem.vs/vaesef.vs` 经 FIPS-197 单块探针 + 300 次随机 CTR 差分验证，Scloud+ AES×5 硬件 CTR 实测 8.26–13.12×。早期"SIGILL"实为 `vrgather.vv vd==vs2` 重叠（规范禁止）误诊，与 AES 指令无关。
   - **zvksh（SM3）/zvknha（SHA2）：ratified 编码 SIGILL，草案编码可用**。K3 实现 ratification 前的草案字码（vs1 字段为真实寄存器）；板上 Bianbu OpenSSL 的指令字（vsm3me/vsm3rnds2/vsha2 等）全部可执行，binutils 2.46 按 ratified 发射则 SIGILL。提取 OpenSSL 函数体（.byte 嵌入）或按草案字码 .insn 发射。SM3 硬件压缩已验证 5.6×（170ns/block vs 参考 947ns），500 轮×1-20 块差分逐位一致。
   - **vrgather.vv 禁止 vd==vs2 重叠**（K3 上 SIGILL）；gather 目的寄存器必须独立。
2. **binutils vnsrl.wx 编码错误**：发射 funct6=101100（SIGILL）；ratified 101000 编码可执行但不窄化（行为错误）。**用 vnclip.wx（101111，正确）替代**；输出在 int16 范围内时裁剪≡截断。
3. **vnclip 源寄存器必须偶数**（EMUL2 组对齐，奇数源 SIGILL）；窄化按当前 vtype SEW 的 2×SEW→SEW：32→16 窄化须先切 e16 vtype。
4. **march 必须保留厂商默认**（gcc -### 探测，含 zvl256b）+ `-mtune=spacemit-x100`；手写精简 march 曾使 AES 慢 2×。工具已自动探测并追加密码扩展。
5. **DRNG 有独立 SM3 副本**：api_pkc/drng.c、api/drng.c、各候选 kat_test/drng.c 都自带 static sm3_bit_compress——只优化 auxfunc 不够，DRNG 副本必须一并替换（kem-01 教训：1.37×→2.45×）。
6. **perf/gprof 对 dlopen 模块符号归因错误**（全部归到 ld-linux/错误符号）。可靠方案：LD_PRELOAD + ITIMER_PROF + SIGPROF 记录 PC（ucontext.__gregs[0]）+ 轮询线程抓 /proc/pid/maps + 离线 objdump 符号化；注意 openssl speed 子进程 _exit 跳过 destructor，需 atfork 重臂 + 周期落盘。
7. **clock_gettime 无 vDSO 加速**（~µs 级），高频插桩会淹没被测函数；用批处理计时或 PC 采样。
8. **深层 Karatsuba 的 int16 截断点**：参考 barrett_reduce(int16_t) 先截断再归约；SEW=32 内核必须在 barrett 前显式截断（vsll16+vsra16），否则大范围输入差分失败。
9. 板卡 SSH 偶发瞬断（分钟级恢复）：板上长任务一律 nohup + 日志落盘 + 轮询。
10. **向量吞吐 1 op/cycle，标量核很宽**：e64/e32 m1 独立 vxor 实测 1.0 cyc/op，依赖链 2.0 cyc/op（256-bit 数据通路）；而标量核跑 XKCP Keccak 达 ~3.75 IPC（523ns/置换 @2.2GHz）。**状态并行向量化密码置换收益有限**：4 路 Keccak-f1600 RVV 内核（寄存器重命名 ρ+π、3 临时 χ、交错调度）差分验证正确但实测 0.90×，理论上限 ~1.2×（指令数下界）。Keccak/类似宽标量友好负载优先优化存储/打包/矩阵路径，不要指望状态并行 SIMD。同理论证：PolarLAC FFT 的 ci16_mul_tw（3 个独立乘法，高 ILP）RVV combine 内核差分逐位一致、单独微基准 1.74×，但整体 FFT 仅 1.02–1.04×（参考在上下文中 gcc 代码生成优于独立标量模型；运行时递归变体 0.62×），不采用（内核存 `_shared/fft/`）。RVV 真正赢的是串行依赖链负载：NTT 蝶形/Montgomery、SM3 64 轮、矩阵点积。
13. **索引 gather/scatter 在 K3 上慢**：hash-07 Dragon 的 5 路 ARX Update 用 vluxei64/vsuxei64 索引加载/存储做 gather/scatter，实测 0.95–1.02×（负优化，已回退）——索引访存逐元素执行，开销淹没 SIMD 收益，且 ARX 高 ILP 宽标量核已能高效处理。RVV 哈希收益来自**连续块**向量化（C Hash nibble SPN 5.5×、QSH axis0 连续块）或**寄存器内 vrgather**（QSH 平面），而非索引访存。
12. **简单可自动向量化循环勿用外联 asm 助手**：kex-06 MAMBA-NIKE 的 int64 Toom-Cook 系数助手（i64_add/sub/shr/mul_scalar）与 schoolbook 基例，gcc -O2 全 march 已自动向量化且内联；替换为外联 RVV asm 函数反而因每次调用开销变慢（实测 0.77–0.92×，负优化，已回退）。此类负载的真正收益需算法级重构（如 ARM 的 uint16 模 Toom-Cook，4× lane + 更廉价运算），而非把已向量化的标量循环搬进 asm。RVV 外联内核只在「参考为位串行/查表等 gcc 无法向量化」的热点上获益（gf2 域乘、环乘法、RM 译码、AES 轮）。
11. **zvbb 旋转立即数**：`vror.vi` 支持 SEW=64 的 6-bit 立即数（0–63，实测可用）；binutils 2.46 **不支持 `vrol.vi` 6-bit 形式**——左旋 n 用 `vror.vi (64-n)%64` 等价发射。
