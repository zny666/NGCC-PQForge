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

`--skip-kat` 或未指定 `--qualify` 的测量均不能作为达标归档依据。零耗时、参数身份不符、确定性输出不符或 KAT 失败均保留为明确状态。原有 5 个排除项与 4 个官方受限项单独登记，不能记为优化达标。

**基线身份锚定源码而非二进制**：参考基线由冻结源码定义——`modules.json` 的 `source_commit` 须等于 `metadata/ngcc/candidates.json` 的 `harness_commit`，且 `build_ngcc.py` 经 `source_snapshot.source_commit()` 逐文件校验 `vendor/ngcc/upstream.json` 的全部源码 sha。qualify 据此源码锚接受基线，**不要求本地基线二进制 sha 与 `performance.json` 的 `module_sha256` 逐字节相同**：开源仓库中外部用户用各自工具链/环境从同一冻结源码重建，必然得到字节不同的二进制，但功能等价、是合法参考。`performance.json` 的 `module_sha256` 保留为最初发布二进制的历史记录；证据中同时记录 `published_module_sha256`、实际 `baseline_sha256` 与 `baseline_source_rebuilt` 标记供审计。因此同源重建无需重冻 `performance.json`。`build_ngcc.py` 默认跳过 `module_output` 中已存在的完整基线（除非 `--rebuild`），全量参考构建只补缺失、不覆盖有效基线。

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
14. **vrgather 索引组 EMUL 必须与表组一致**：`vrgather.vv vd, vs2, vs1` 用 m8 表（256 字节 LUT，e8@VLEN256）配 m2 索引时，索引 ≥64 的元素返回 0（表可达范围被索引组 VLMAX=64 限制），差分在 n=6/in=70 处暴露。**索引、表、目的全部用同一 m8**（如表 v8、索引 v16、目的 v24，三者互不重叠）后 n=1..200 全匹配。另：**索引勿用 v0**（mask 寄存器）。此路径让「秘密索引查表」变得常数时间——标量秘密索引 LUT 会经 cache 泄露，vrgather 执行时间与索引无关，故 sign-05 SM4th 的 norm-witness LUT 可安全向量化（LUT 与比特串行 GF8 求逆路径已全 256 输入差分一致）。
13. **索引 gather/scatter 在 K3 上慢**：hash-07 Dragon 的 5 路 ARX Update 用 vluxei64/vsuxei64 索引加载/存储做 gather/scatter，实测 0.95–1.02×（负优化，已回退）——索引访存逐元素执行，开销淹没 SIMD 收益，且 ARX 高 ILP 宽标量核已能高效处理。RVV 哈希收益来自**连续块**向量化（C Hash nibble SPN 5.5×、QSH axis0 连续块）或**寄存器内 vrgather**（QSH 平面），而非索引访存。
12. **简单可自动向量化循环勿用外联 asm 助手**：kex-06 MAMBA-NIKE 的 int64 Toom-Cook 系数助手（i64_add/sub/shr/mul_scalar）与 schoolbook 基例，gcc -O2 全 march 已自动向量化且内联；替换为外联 RVV asm 函数反而因每次调用开销变慢（实测 0.77–0.92×，负优化，已回退）。此类负载的真正收益需算法级重构（如 ARM 的 uint16 模 Toom-Cook，4× lane + 更廉价运算），而非把已向量化的标量循环搬进 asm。RVV 外联内核只在「参考为位串行/查表等 gcc 无法向量化」的热点上获益（gf2 域乘、环乘法、RM 译码、AES 轮）。
11. **zvbb 旋转立即数**：`vror.vi` 支持 SEW=64 的 6-bit 立即数（0–63，实测可用）；binutils 2.46 **不支持 `vrol.vi` 6-bit 形式**——左旋 n 用 `vror.vi (64-n)%64` 等价发射。

## 探索与核实记录（Phase 10–12）

**Phase 10 探索与诚实记录（签名 + 哈希）**：本轮对签名/哈希候选先墙钟剖面（pcprof ITIMER_PROF）再决定优化点。已落地：Galas（zvbc clmul）、Juzi（SPN 整轮向量化）、TSUOV（硬件 SM3）、Garnet（zvkned AES，below_target）。剖面核实为**无收益**并移除 overlay 的：sign-30 TRINE（参考 0/640 采样落在模块内，运行时由 libc transcript 缓冲内存traffic主导，硬件 SM3 端到端仅 1.03×）、hash-21 Neulaser（GCC 已把常量 `% (2^32−5)` 强度削减为乘移，asm 归约反而增加调用开销，0.95×）。哈希普查：剩余 27 个哈希中仅 Juzi/Garnet/Neulaser 具 RVV 友好结构，其余 24 个为 ARX/比特切片/Keccak 族（K3 标量核 ~3.75 IPC 优于向量 1 op/cycle，RVV 无收益）。Garnet 对角混合向量化实测由 1.72× 降至 1.32×（6 次 vrgather 旋转 + 掩码 xtime 开销超过标量），已回退保留标量。

**与 AArch64 实现交叉验证（同步 origin/main 后参考 ngcc-opt-aarch64）**：① Neulaser——移植 aarch64 的 `pqf_nl_fbatch`（4 路 F 批量 + 256 字节查表 S 盒 + eor3 旋转合并）为 RVV（vrgather S 盒 + zvbb vror，复用 aarch64 重组后的 C 胶水），完整 KAT 通过但 K3 端到端 **0.56–0.66×（更慢）**：4 路短 lane + m8 vrgather + 频繁 e32↔e8 vtype 切换开销远超 K3 强标量核，与 aarch64（M4 Pro NEON TBL 廉价）收益相反，已移除。② TRINE——aarch64 靠 NEON 四路矩阵约减（mul 组件降 54.9%、rect 降 82.3%，端到端 128 降 20%/512 降 35%）；但 K3 剖面 0/640 采样在模块内（按地址范围匹配可靠），矩阵+SM3 合计 <1.5%、libc transcript 缓冲主导，故矩阵向量化在 K3 无法转移（M4 Pro 内存相对计算更快，矩阵占比更高）。结论：两候选的 aarch64 收益源于平台瓶颈差异，K3 上标量/内存主导，RVV 无收益。③ DKEM/ADKEX——移植 aarch64 的 SM3 前缀状态缓存（pseudoXOF：msg 固定、计数器追加末尾，预压缩 IV+msg 一次后每计数器只压尾块），KAT 通过但 K3 端到端中性（DKEM 2.12/2.30/2.98× ≈ 旧 2.17/2.27/3.01×）：SM3_df 计数器在前不可缓存、可缓存 XOF 占比小且 hw SM3 已极快，已回退。**最大成果**：kem-36 TRIKE 移植 aarch64 位平面并行计数器解码器（见上），decaps 由 1.3–2.9× 跃升至 15–21× target。

**剩余签名 + 24 哈希逐个墙钟剖面核实**：① 签名 sign-02 BiT / sign-34 YuanYang / sign-13 GreatWall——按模块地址分桶的 pcprof 显示采样几乎全落在 libc（GreatWall 320/322、YuanYang 8/8、BiT 1/1，模块内 0），与 TRINE 同为 libc/内存主导，模块 crypto 优化端到端无收益（NTT/比特切片 MQ 本身亦非 K3 RVV 强项）。② 24 个"推断无收益"哈希逐个剖面：12 个 baseline 在板（hash-06/08/09/10/12/14/16/17/18/23/25/30）热点均为置换本身；其中 **hash-17 MasterCube 经核实纠正误判并落地 3/3 pass**（MAndRXs 是 48 独立 uint16 lane 逐元素运算，非比特切片 SWAR，RVV e16 有收益）。其余 Duet/TaiChi/LLH/QILIN/MEGASCON 为 uint64 比特平面 SWAR（已 64 路并行）、Cuishen/Eijen/FEILIAN 为串行 ARX 链、Laurus/ZC-DM 为 Keccak 字置换——K3 标量核均优于或持平 RVV，无收益。另 12 个哈希（hash-01/02/15/19/20/26/28/29/31/32/33/34）baseline .so 已随 213 清理丢失、重建 sha 与 published 不符无法正式 qualify，结构普查同属比特切片/ARX/Keccak 族。结论：逐个核实后仅 MasterCube 为漏网真收益，已落地。

**12 个丢失 baseline 哈希的深入核实（用 212 重建版作功能等价 baseline）**：重建后逐个剖面，发现 **hash-02 AXIS 又一 TRIKE 式漏网点**——`axis_reupfull_constant_seq32`（占模块内 62%）是逐位提取循环（32×8 次 `axis_get_bit` 从公开 1536 位常量流按 stride 取位）。因 message_seq 仅是 position=(padded_bits+beat*8)%1536 的纯函数、常量公开固定，**离线预计算 table[1536][8] 嵌入 .rodata**，把逐位循环换成 O(1) 32 字节查表（`asm/axis.S` `pqf_axis_reupfull`）。直接配对实测（重建 baseline vs 优化，30 样本，public_case_fnv1a64 全一致）：AXIS-512 3.05×、768 2.58×、1024 2.93×。**经授权在 212 重冻 hash-02 baseline**（更新 performance.json 三条 module_sha256 为功能等价的 212 重建值，213 原件已失、仅嵌入构建路径不同），正式 gated qualify 确认 **3/3 pass（3.12/2.62/2.91×，90 样本）** 并发布。其余 hash-01 AFS（mds_col GF(32) Cauchy MDS，比特切片 SWAR 已字宽并行）、hash-15/33 Keccak、hash-19/20/26/28/29/34 比特切片、hash-31/32 ZC Keccak chi——K3 标量核均优于或持平 RVV，无收益。

**Phase 11（aarch64 已优化但 rva23 未优化候选中选 3 目标）**：① **kem-05 BIKE-MLThre 落地 3/3 target（8.6–19×）**——参考 gf2x 逐位 `xor_cyclic_shift`/`poly_from_bytes`（O(R_BITS) 位 gather）算法级低效，字级打包 + 双周期缓冲 + RVV funnel 旋转内核（`asm/bike.S`）+ 字级 Euclid 求逆，复杂度降 ~64× 且向量化（详见 evidence/kem-05）。② **sign-21 ReSolveD-ɑ 落地 4/8 达标（160/256 6.86–24.62× target）**：初判 `bf256_mul` 归约本就是高效字级 shift/xor 折叠、`poly64_mul` base clmul 化实测 1.0×（域乘非计时瓶颈）；经 perf 剖面核实真热点为 **AES PRG**，zvkned `vaesz/vaesem/vaesef` 硬件 AES（10/12/14 轮）落地 160f/160s/256f/256s target；384/512 为 Rijndael-256（256 位分组）/SHACAL2 非 AES，1.0× below_target 如实记录。③ **kex-06 MAMBA-NIKE 落地 5/5 target（4.47–7.29×）**：初判 Toom schoolbook base vmul 化 1.0×；改为 **int64 递归 Toom → uint16 模 2^16 单层 Toom**（q=2^13 整除 2^16，精确除法换奇模逆元 1/3、1/9、1/15，eval7/conv64/interp7 RVV 内核），单层避免递归 /12 每级丢 3 位，模 2^13 折叠正确。结论：Phase 11 真收益为 BIKE（逐位→字级重构）、sign-21（剖面纠正后 AES PRG 硬件化）、kex-06（模精度重构单层 Toom），再次印证"算法级低效重构 / 真实热点剖面 >> 单纯内核替换"。

**Phase 12（再选 3 KEM + 3 SIG）**：选定 kem-15 FLIT / kem-25 NEV / kem-19 Lore + sign-22 Rhyme / sign-03 CEDRUS+C / sign-20 QingLuan，逐个 perf 剖面后优化。① **最大成果 sign-03 CEDRUS+C 8/8 target（3.99–4.51×）**——WOTS 哈希签名 SM3 硬件化（zvksh）。② **真实深入优化但 below_target**：kem-15 FLIT（硬件 SM3 + RVV Montgomery NTT 蝶形 e16 宽化 + zvbc clmul 把 F₂ 解码逐位 shift-XOR 改字级无进位乘，1.43–1.84×）；sign-22 Rhyme（硬件 SM3 + keygen 运行期素数 Barrett 去硬件除法，perf 证实 keygen 占端到端 97.5%，剩余 ntt_cyclic 已 Barrett、大整数 zi_add/abs_sub/zi_mod_exact 移位减法固有昂贵，1.08–1.19×）。③ **剖面核实非 SM3 无清晰深入点**：sign-20 QingLuan（SM3 占 ~56% 已硬件化，restr_val 是 PARAM_Z=7 的 oblivious 表扫描属调用频次主导、fq_mul 参考已常数 Barrett；尝试 XOF 直接块压缩稳定 qualify 均值持平偏降、RVV vwmaccu 矩阵乘微测试通过但集成 CRYPTOFAIL，均回退保留 SM3-only，1.58–2.36×）；kem-25 NEV（perf 由 pqf_system_random 66% 平台 RNG 主导，crypto 占比小，1.37–1.96×）；kem-19 Lore（perf 扁平：indcpa/sparse_mul/ntt/basemul/pack/sampler 各 ~3–7% 无单一热点，SM3 变体 DRNG 硬件化 2.01×、SHAKE 变体 ~1.0×）。结论：K3 向量 ~1 op/cycle 对短 lane Montgomery 蝶形/小域矩阵乘收益有限，算法级（硬件 SM3、clmul 解码、运行期模 Barrett）与真实热点剖面仍是主杠杆；其余诚实 below_target 归档。

**Phase 13（再选 3 KEM + 3 SIG，perf+反汇编逐个核实热点）**：① **sign-04 CEDRUSɑ 8/8 target（4.00–4.34×）**——WOTS 硬件 SM3，复制 sign-03 配方。② **kem-34 Rudraksh2 2/3 target（256/512 3.65/3.77×，128 2.45×）**——perf 纠正：sm3_bit_compress 占 87%（非 NTT），硬件 SM3。③ **kem-17 HQPQ 3/4 pass（3.41/3.04/2.51×，hep-qc-7 1.46×）**——perf 纠正：SM3 占 79.7%（非 gf2x，参考 gf_carryless_mul 已高效）；硬件 SM3 + 移植 aarch64 平台中立的字级矩阵位访问（内联 vect_get/set_bit、列索引外提）。④ **sign-05 Chinith loose 2.13–2.21×（below_target）、tight ~1.0×**——perf self% 误判内联子函数调用方，反汇编确认真热点是 bf8_inv_sm4（GF8 求逆 in^254，经 sm4_norm_inv_from_norm_prover），非 witness norm-nibble；用参考预计算 256 项 GF8 逆 LUT + 常数时间 vrgather 查表（解锁参考因 cache 侧信道禁用的查表路径），覆盖 8 个 bf8_inv_sm4 参数。⑤ **sign-33 VDOO 仅 vdoo_256 1.42×（below_target）**——RVV e32m4 塔域 GF256 madd，128/512 中性偏负（对齐回退/K3 向量对已 4 路 SWAR 收益有限）已回退。⑥ **sign-10 Facto-DSA 1.05–1.22×（below_target）**——硬件 SM3 + add_linlin_to_quad 外提 coeff*ai；真热点 sig_keygen 的 MQ 映射合成（aarch64 亦未优化）K3 小域散写收益有限。结论：perf 的 self% 会把内联子函数单独计入而误判调用方，须反汇编确认调用链；vrgather 让秘密索引 LUT 常数时间，是 K3 上「参考禁用查表」热点的通用解锁手段。

**Phase 14（再选 3 目标，perf 普查剩余候选热点）**：① **kex-05 LoomKEX 2.09–2.44×、sign-23 SHUTTLE 2.2–2.3×（below_target）**——perf 确认 sm3_bit_compress 占 61%/62%，zvksh 硬件 SM3；剩余 ~39% 为 NTT/多项式（s256_ntt），K3 向量收益有限。② **sign-28 sydo 160/256 1.2–1.6×、512 ~1.0×（below_target）**——aes_encrypt_words（T-table）占 51%，含 AES-128/192/256（128-bit 块）与 Rijndael-192/256（192/256-bit 块）两路；zvkned 硬件 AES 仅命中 128-bit 块路（aes_encrypt_words 51%→33%），Rijndael 路 zvkned 不适用（仅 128-bit 块）、T-table 大表 gather 在 K3 慢，512 参数 Rijndael 主导故无收益。结论：剩余未优化候选经 perf 普查多为扁平剖面或 K3 不友好热点（Rijndael-256、isogeny 域算术 fiat_p255、MQ 映射合成、已 4 路 SWAR 的 GF256 塔域），SM3/AES 主导者已挑出优化；zvkned 对 Rijndael-256 无效是 sign-21/sign-28 共同边界。

**Phase 15（再选 3 目标，perf 普查 SM3 主导候选）**：① **sign-11 FlexTree 160f 2.75×（pass）/160s 3.94×（target）**——sm3_bit_compress 占 81%，zvksh 硬件 SM3（aarch64 四路 NEON 1.59–2.18×，K3 硬件更优）；256s 因 212 重建基线 API 正确性校验失败未纳入（基线问题非优化），384/512 基线缺失。② **sign-08 DARTS 3/3 pass（2.68–2.8×）**——SM3 占 67%，硬件 SM3。③ **sign-07 CS 3/3 below_target（1.78–2.27×）**——SM3 占 48%，硬件 SM3。**放弃 kem-31**：perf modmul 55.8%（13 字 59-bit 基数 Montgomery，串行 carry 链），但 aarch64 证实 Fp/Fp2 融合内联端到端 ~0% 收益（modmul 已是高效标量、carry 链串行 RVV 无益），故不投入。结论：SM3 主导（>60%）候选硬件 SM3 收益稳定达 pass/target；多精度 Montgomery carry 链与 GMP 大整数（sign-27 SQIsign）非 K3 RVV 友好。

**Phase 16（再选 3 目标）**：① **sign-18 Origami 3/4 pass（256/384/512 2.5–2.6×，128 2.48×）**——perf 纠正：sm3_bit_compress 占 72.6%（AES-128 CTR/256 ECB 占比小，非 aarch64 主攻的 AES），zvksh 硬件 SM3；evaluate_public_map GF16 10.7% 为剩余可优化点。② **kem-39 WeaverKEM 3/3 below_target（1.94–2.49×）**——SM3 36.5%，硬件 SM3。③ **kex-03 CreTAKE 6 个 K2K-PLAC/ZEN 参数 below_target（~1.9×）**——SM3 38%，硬件 SM3；其余 K2S/S2K/S2S 含 BiT 子协议 libc-bound 不纳入。注意：build_ngcc --only 会覆盖 modules.json 为仅含该候选，须随后从全部 build/modules/*.so 重生成完整 manifest，否则其它候选 qualify 报「baseline package missing」。

**Phase 17（再选 3 目标，剩余大收益点渐稀缺）**：① **sign-24 Sigurd 3/3 below_target（1.28–1.61×）**——SM3 22%，硬件 SM3；rs_eval_codeword（GF(2^16) RS 编码 51 点 NTT）用 65536 项 log/exp 大表，vrgather 容纳不下、索引 gather K3 慢，非 RVV 友好。② **kex-07 NEV_AKE 9 参数 below_target（~1.6×）**——SM3 21%，硬件 SM3。③ **kem-08 BW_KEM 3/3 below_target（1.72–2.36×）**——SM3 20%，硬件 SM3。**放弃 sign-09 DOVE**：_gf256v_madd_u32 占 83%，但其 GF16/GF256 塔域表示与 sign-33 不同（gf16.h 无 gf4v_mul_2_u32、调用方混用 gf16v_madd），复用 sign-33 RVV 常量致 CRYPTOFAIL；修复需推导其塔域常量且 K3 对已 4 路 SWAR 收益边际，不投入。教训：GF256 塔域 RVV 内核的约减常量依域表示而异，跨候选复用前须差分验证；gf256.c 若定义 gf256v_madd 函数则 #define 重定义会冲突，只改调用方。

**Phase 18（再选 3 目标）**：① **sign-19 Phoenix-SM3 6 参数（128/192/256 f/s）3.05–3.73×（192f/s target，余 pass）**——perf crypto_hashblocks_sm3 占 88.67%（SPHINCS+ 式字节态 SM3，非 auxfunc）；hw SM3 桥接 load/store_bigendian_32 字节态↔字态，**关键修复**：hw 内核要求 blocks>=1（inlen<64 跳过）、返回 inlen%64 剩余字节匹配原增量语义（首版未守卫致 SIGSEGV）。384/512 基线身份待核未纳入。SHAKE 变体 Keccak 不纳入。② **kem-33 QUBE 5/5 below_target（1.2–1.5×）**——SM3 20.5% + gf_carryless_mul（GF8 窗口化常数时间乘）21%，硬件 SM3；aarch64 仅优化 SM3 未碰 gf2x，GF8 clmul+约简复杂暂不做。③ **sign-16 Octarine 3/3 below_target（1.64–1.68×）**——SM3 35% + NTT 28%，硬件 SM3（128 exp 4.5× 系小样本异常，qualify 1.68× 为准）。

**Phase 19（再选 3 目标 + kem-33 GF8 深入）**：① **sign-17 OPSsig 3/3 pass（~3.0×）**——SM3 71.9%，硬件 SM3。② **kem-03 BAG-Loong 128 pass（2.63×）、256/384/512 below（1.67–1.89×）**——SM3 72%（128），硬件 SM3（与 kem-18 Loong 不同候选）。③ **sign-15 lwrdsa 4/4 below（1.46–2.05×）**——SM3 55%，硬件 SM3。④ **kem-33 QUBE GF8 clmul 深入（1.2–1.5×→2.0–2.7×，qube-256 pass）**——gf_carryless_mul 是完整 8×8→16 位 carry-less 乘（窗口化 ~30 op），改标量 zbc clmul 一条指令；**march 缺标量 zbc（工具 MARCH_ADDITIONS 只含 zvbc 向量），用 `.insn r 0x33,0x1,0x5` 编码 clmul**，全 65536 输入差分匹配。教训：carry-less GF(2^m) 乘（无约简）直接对应 clmul 指令，是 K3 独享汇编收益点；标量 zbc 不在默认 march 时用 .insn 编码绕过。

**已优化候选剩余热点复查（kem-03 范例）**：对中等收益候选的**优化版** perf 复查剩余热点。kem-03 BAG-Loong SM3 优化后 rbc_elt_mul 仍占 34%（GF(2^47/67/83/97) 比特串行 carry-less 乘）；clmul schoolbook 乘积（pqf_clmul_acc，product+1 防 128 位溢出）替换比特串行循环、模约简保留，**1.67–2.63× → 3.14–3.58×（128 target、余 pass，全 4 达标）**。结论：SM3 硬件化后须复查剩余热点，GF(2^m) carry-less 乘（rbc_elt/gf2x）是 clmul 通用收益点；"发现不了新优化点"前应复查已优化候选优化版的 perf 剩余分布。其它剩余热点：sign-15 toom4_32/schoolbook_8（N8=8 短 RVV 待测）、sign-24 GF2^16 大表（难）、sign-16 NTT（边际）。

sign-15 lwrdsa 剩余热点复查：Toom schoolbook_8（N8=8 uint32 MAC）RVV vmul.vx+vadd 向量化，1.46–2.05× → 1.48–2.36×（边际但稳定正收益，N8=8 短基例符合 kex-06 教训：短 schoolbook RVV 收益有限）。复查结论：GF(2^m) carry-less 乘（kem-03 rbc）clmul 收益大（全达标），短整数 Toom schoolbook（sign-15 N8=8）RVV 收益边际；剩余热点复查优先找 carry-less GF 乘/clmul 与硬件密码指令点。

kem-17 HQPQ 剩余热点复查：SM3+位访问优化后 gf2x karatsuba_mul 仍 13.6%（schoolbook_mul n≤16 比特串行 n×64 shift-xor）；clmul schoolbook（pqf_clmul_acc，n² 次）替换，hep-qc-1/3 升至 target（4.04/3.72×）、5 pass（3.25×）、7 1.66×。再次验证 carry-less GF(2) 多项式乘（gf2x/rbc_elt）→ clmul 是 K3 通用剩余收益点。kem-15 basemul（4.42%）、sign-05 bf128_mul（4.28%）占比小收益有限；sign-05 主剩余热点 pqf_bf8_inv1（vrgather LUT 表重载）属逆运算非乘。

**Phase 20（哈希覆盖率普查 + CHIME 漏网纠正）**：针对「提高 hash 覆盖率」逐个读核普查 24 个未优化哈希，确认绝大多数确属 K3 不友好：Keccak 类（hash-01 AFS p1600 ARX S-box + 比特切片 GF(32) Cauchy MDS、hash-07 Dragon S[5][5]、hash-14 Laurus / hash-15 Litchi F1600、hash-30/31/32 ZC-DM/DMC/EDMC ZuD-1280 20-lane theta/rho/pi/chi、hash-33 Thunder state[25]）每 lane 变量旋转 + 跨 lane 扩散；ARX 串行链（hash-06 Cuishen / hash-09 Eijen / hash-10 FEILIAN rotl64+add+xor、hash-08 Duet / hash-12 Iphe）；uint64 比特切片 SWAR 已 64 路并行（hash-16 LLH / hash-18 MEGASCON / hash-19 MoFang 3-bit Sbox+MDS / hash-20 Mozi bitSliceMDS / hash-23 QILIN / hash-25 TaiChi P1920 / hash-28 XRH-1 / hash-29 XRH-2 sbox_hw25_bitslice64 / hash-34 WChain 9-lane 变量旋转）。K3 标量核 ~3.75 IPC 优于或持平 RVV ~1 op/cycle，无收益。

**唯一漏网 hash-26 CHIME（Phase 10 误判比特切片，逐核纠正）**：CHIME 虽属 Keccak 类海绵置换，但状态为 **6 组 × 4 uint64 lane（=256 bit/组）**，恰好映射 K3 VLEN=256（e64m1 vl=4）；所有旋转量为**常量**（29/31/13/7/5，非 Keccak-f 的 25 lane 各异 rho），chi 逐 lane 布尔，分支交换是组间寄存器轮转。参考实现状态常驻内存、每条 `for i=0..3` 重新 load/store、shuffle 需 unpack/pack u32x4，访存与串行依赖主导。RVV 落地（`asm/chime.S` `pqf_chime_permute`）：6 组载入 v8–v13 **全轮次常驻寄存器**消除逐轮访存；shuffle 全用 e64 常量索引 vrgather（`sh_0x4e=gather[1,0,3,2]`、`sh_0x39=(x>>32)|((gather[1,0,3,2]&MASK32)<<32)`、`pq_0x93=gather[3,0,1,2]`、`p128=gather[2,3,0,1]`）**无 vtype 切换**；常量旋转 vsll/vsrl/vor（移位量预置标量寄存器，vsll.vx 不接受立即数）。gated qualify（重建 baseline 源锚定、完整 KAT、90 样本、cpu2@2.2GHz、hash-repetitions 512）：**CHIME-1024 3.70× target、CHIME-512 3.49× pass，2/2 达标**，hash 覆盖 11→12/35。教训：**Keccak 类置换不必然是 K3 不友好**——判据是「固定宽度 lane 组匹配 VLEN + 常量旋转 + 逐元素 chi」而非「是否海绵/chi」；CHIME 4-lane 256-bit 组与 MasterCube 48 independent uint16 lane 同属普查误判后逐核纠正的 RVV 友好结构。剩余 23 哈希读核确认无清晰 RVV 收益点，哈希覆盖率受算法结构（自定义 ARX/比特切片/Keccak 变量旋转）根本限制。

**Phase 20 续（CHIME 汇编深入：学习 aarch64 FEAT_SHA3 调度，不拘泥基础 RVV）**：aarch64 CHIME 用 `BCAX`（a^(~b&c) 单指令 chi）、`XAR`（旋转+异或）、`EOR3`（三输入异或）+ 寄存器重命名展开吸收分支轮转，绝对耗时远低于 K3（M4 Pro 宽核 + 融合指令）。K3 无融合指令，用 zvbb + 调度逼近：① **zvbb `vror`** 单指令旋转替代 vsll+vsrl+vor，**`vandn`** 把 chi 从 3 指令降到 2（vxor(a,vandn(c,b))）；② **6 轮寄存器重命名展开**消除全部 rp_fwd/rp_rev 的 vmv（6 轮映射回恒等，余数轮复用重命名轮体 + 按映射存储）；③ **解除依赖链**：独立旋转/洗牌 hoist 到同一 ILP 阶段再累加，两 chi3 组交织 6 路 vandn（CHI6）；④ 省 sh_0x39 冗余 &MASK32（<<32 已丢高位）。逐步实测：基础 RVV 3.70×/3.49× → zvbb 4.60×/4.29× → 重命名展开 4.95×/4.37× → 解除依赖链 5.13×/4.74× → 余数轮重命名 5.41×/4.79× → CHI6 交织 qualify 确认 **CHIME-1024 5.21×、CHIME-512 4.82×（均值比 5.28×/4.87×），2/2 target，完整 KAT 通过**。教训：K3 向量有延迟停顿，**软件 ILP 重排（hoist 独立操作、交织独立组）实测有收益**，不止减指令数；aarch64 的寄存器重命名展开思路可移植到 RVV 汇编消除数据搬运；zvbb vror/vandn 是 Keccak 类 chi/旋转的通用降指令手段（无 BCAX/XAR/EOR3 融合指令时的次优替代）。

**Phase 20 续（MasterCube hash-17 剩余热点深入：已优化候选再优化范例）**：用户问「其他 hash 能否汇编深入优化」。perf 复查已优化 MasterCube（仅 MAndRXs 向量化）发现 **MAndRXs 仅占 14.65%，~83% 仍标量**（MasterCube512_plain 内联 CrossMixs/MixColumns/MixRows/SwapRows 50.59% + _core_inverse 18.24% + ShiftRows 14.49%）——典型 Amdahl 天花板（2.55×）。逐子操作 RVV 化（`asm/mcube.S`）：ShiftRows/MixRows 用预计算 ±i/±2 vrgather 索引（48 lane 一次 gather）；CrossMixs 把 pair64[6][4] 视 6 个 e64m1 块做 out[i]=x[i]^x[(i+1)%6]^x[(i+4)%6]；MixColumns 4 组三行 e16 XOR，**第一/二循环公式不同**（首组 r0'=r2^r4、次组 r0'=r0^r4，差分测试捕获）→ 4.7×。再融合每轮 6×MAndRXs 为单内核（左右半常驻 e16m4 v8/v12，消除调用间冗余 load/store，正/逆序各一）→ **5.2×（3/3 target，完整 KAT + 200–300 组随机差分）**。教训：**已优化候选须 perf 复查剩余分布**——只向量化单个热点会留 Amdahl 天花板；逐元素/移位子操作（即使非主热点）批量 RVV 化 + 融合相邻内核消除访存，可把 pass 候选推到 target。同法适用 QSH（2.12×）/Vedak（2.9×）/AXIS-768（2.76×）等已优化但低于 target 的 RVV 哈希。

**Phase 20 续（Vedak hash-27 整轮寄存器常驻融合）**：perf 复查 Vedak（S/L/P 三内核已向量化）发现三内核各占 ~30% 且**每轮各自 load/store 320 字节状态**（40 轮 ×3 次往返）。融合 `pqf_vedak_p40`：40 字状态常驻 v1–v10（10 个 e64m1），40 轮全程不落地，S（e8 nibble LUT 每组 32 字节）/L（vxor 网络）/P（PI gather+ALPHA 掩码 vror+RHO e32 vror）/AC（lane0 掩码 vxor）寄存器内完成，仅首末轮访存。**2.9× → 5.5×（3/3 target，完整 KAT + 100 组随机差分）**。教训：**已向量化候选的剩余杠杆是消除内核间访存**——把整轮状态常驻寄存器、融合相邻内核，比单内核微优化收益大得多（与 MasterCube 融合 MAndRXs 同理，但 Vedak 是整轮融合）。**新 K3 quirk（15）**：`vsetvli zero, zero, e8, m1`（rs1=x0 设 vl=VLMAX 形式）在 K3 触发 **SIGILL**，须 `li t0,32; vsetvli zero,t0,e8,m1` 显式寄存器设 vl（差分测试定位）。QSH（hash-24）perf 显示 galong ARX + plane 已占 ~83% 且轮内 plane→galong 串行依赖（无 ILP 空间），AXIS（hash-02）核心为高效比特切片 SWAR（reupfull 已优化低效位提取）——两者结构不同于 MasterCube/Vedak 的「低效标量子操作/内核间访存」，需另评估。

**Phase 20 续（QSH/AXIS 评估结论）**：QSH（hash-24）galong32 用 e64 lane 手动 32 位旋转（vsll+vsrl+vor+vand 4 op），试改 e32 lane + zvbb `vror.vi`（1 op）+ 自然 mod-2^32 vadd（去掩码），op 数 ~40→16，但实测 QSH-512 **2.12×→2.13× 无收益**——ARX quarter-round 是**串行延迟受限**（a+=rotl(b);d^=a;d=rotl(d);… 逐步依赖），减 op 数不缩短关键路径，已回退。QSH 轮内 plane→galong 串行依赖、plane 为高效 m8 vrgather，无 ILP/融合空间。AXIS（hash-02）核心 sbox_new_formula 为高效比特切片 SWAR（uint64 位平面已 64 路并行，extract_seq32 跨字移位），reupfull 已优化低效常量位提取，剩余无清晰 RVV 收益点。**结论：MasterCube/Vedak 式「低效标量子操作向量化 / 内核间访存融合」收益大（2.5→5.2×、2.9→5.5×），但 ARX 串行延迟受限（QSH）与高效比特切片（AXIS）不适用此法**——须按热点结构区分，不能一概而论。

**Phase 21（再选 3 目标：aarch64 features 信号 + perf 普查未优化候选）**：以 aarch64 required_features 为 K3 可移植信号（FEAT_AES→zvkned、FEAT_PMULL→zvbc/scalar clmul、FEAT_SHA256→zvknh、SM3→zvksh；FEAT_SHA3/AdvSIMD 多为 K3 不友好），perf 普查未优化 KEM/KEX/Sign 选定 sign-14 Lynxer / sign-29 Tins / sign-13 GreatWall。① **sign-14 Lynxer 5 参数（160f/s、256f、384f、512f）2.67–3.78×（512f target）**——perf bf8_mul 61.35%（GF(2^8)/0x11b 比特串行）→ 标量 zbc clmul（.insn）+ 3-clmul 归约（p=clmul(a,b); t=clmul(hi,0x1b); t2=clmul(t>>8,0x1b); lo^t_lo^t2），全 65536 差分；AES MixColumns 亦经 bf8_mul 一并加速；SM3 硬件化。② **sign-29 Tins 128/256 2.77/2.94× pass**——SM3 占 77% 硬件化；**关键纠正**：首版仅替换 auxfunc.c sm3_bit_compress 实测 1.20×，perf 优化版发现热点 SM3 在 **drng.c**（71% 仍标量，auxfunc 仅 3%），补替换 drng.c 后 1.20→2.79×。③ **sign-13 GreatWall 128f/192f/256f 3.25/2.73/2.65× pass**——perf AES ~72%（mix_columns_nb 39%+rijndael 24%），aes_encrypt_block_portable 为 128-bit 分组 AES-128/192/256 → zvkned pqf_aes_enc_block（复用 sign-21），200 组差分；after_sbox OWF 路径与 Rijndael-192/256 及逐比特 GF137 未纳入。**教训**：(a) 同名 sm3_bit_compress 常在 auxfunc.c 与 drng.c 各一份，**须 perf 优化版确认热点文件**，只替换一处会漏掉 DRNG 主热点（Tins 1.20→2.79×）；(b) aarch64 features 是 K3 可移植收益的快速筛选信号；(c) s 变体/512 大参数单样本可达 6–30 s，qualify 耗时过长本轮择 f 变体与中小参数纳入。剩余未优化候选多为 NTT/Keccak/比特切片/逐比特 GF（K3 不友好或需字级重构）。

**Phase 22（三个未优化 KEX：kex-02/04/08）**：KEX 覆盖 6→8/9。① **kex-02 AFS-KEX（BW-KEM/Kyber 型）C128/256/512 1.75/2.12/2.40× below_target**——perf SM3 ~46% 硬件化（auxfunc+drng）降至 ~10%；CBD 采样（eta1=6/eta2=5）占 ~26% 为剩余热点，试 bit-reservoir+cpop 替换逐比特 get_bit（差分等价）但 **cbd_eta 反由 26%→54%**（reservoir 数据依赖 while 分支预测失败）C128 1.76→1.06× 回退已撤销；CBD 需无分支字级提取/RVV，Kyber NTT carry 链 K3 收益有限。② **kex-04 DKEX（Dilithium/ML-DSA 型）128/256/512 1.14/1.14/1.49× below_target**——SM3 仅 ~11% 硬件化，主热点 Dilithium NTT（montgomery_reduce+ntt/invntt ~32% 串行 carry）与 Keccak-f[1600]（12.85% 变量旋转）K3 不友好。③ **kex-08 NIIKE 未纳入**——**同源/isogeny 类**（gf/fp.c fp2.c 自定义 Montgomery spint=uint64 carry 链、ec/xisog/xeval），K3 不友好（同 SQIsign），且 complete_protocol **~61 s/样本** qualify 不现实（perf mmap 亦受限）。**教训**：KEX 类多为 NTT/Keccak/isogeny/CBD（K3 不友好或串行 carry），SM3 硬件化收益受 SM3 占比限制；CBD reservoir+popcount 因分支预测失败反而更慢（须无分支字级或 RVV）；isogeny 大整数 K3 无清晰收益且运行时长使 qualify 不可行。
