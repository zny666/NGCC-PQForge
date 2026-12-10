# NGCC-PQForge RISC-V 优化与测试计划（目标平台：SpacemiT K3）

[English](OPTIMIZATION-PLAN-en.md)

日期：2026-12-06。代码落点 `vendor/ngcc-opt-rva23/<id>/`，证据落点 `benchmarks/ngcc-opt-rva23/`。
方法论沿用本仓库优化约定（`docs/zh/optimization.md`）与 jdk-pqc RISC-V 优化经验
（`~/jdk-pqc/results/deep-opt-20261204/优化方法与修复问题报告.md`）。

## 0. 目标与硬性约束

- **目标平台**：K3 真机 `k3-p212`（SSH 别名，密钥认证），8 核 @2.2GHz，VLEN=256（板上 `csrr vlenb` 实测 =32），
  kernel 6.18.3，原生 Bianbu gcc 15.2.0。仓库禁止 reference/asm 模块交叉编译（CMakeLists.txt:122），**正式构建全部在 K3 原生进行**。
- **实际 ISA**（板上 /proc/cpuinfo 实测）：rv64gcv + zba/zbb/zbc/zbs + zvbb/zvbc/zvkb/zvkg/zvkned/zvknha/zvknhb/zvksed/zvksh/zvkt/zvfh 等。
  **无 Zacas/Zabha** → 非完整 RVA23U64。约束：
  1. 优化内核不得依赖 Zacas/Zabha（jdk-pqc 教训：`-mcpu` 隐含 amocas 曾致 K3 启动段错误）；
  2. 测量证据如实记录实际 ISA 字符串 + 与 RVA23U64 的差异清单，不冒充完整 profile（见 Phase 0.4 门槛适配）。
- **K3 独有优势**（相对旧认知修正）：有 `zvbc`（GF(2) 无进位乘 vclmul）、`zvksed`（SM4）、`zvknha/zvknhb`（SHA-256/512）、`zvkned`（AES）、`zvbb`（vrol/vror/vwsll/vbrev）。
  多变量/码基/SM4/AES/Keccak 类候选均有指令级命中点。
- **验收口径**（沿用 aarch64）：同参数、同接口、同确定性输入；端到端加速 **≥2.5× 及格、3.5× 期望**；
  KAT 全参数通过 + 全 API 字节级差分 + 整数 oracle；负结果如实归档，不 cherry-pick。

## 1. 环境事实（已核验）

| 项 | 状态 |
|---|---|
| k3-p212 | 空闲（load 2.0 来自内核 vq D 态线程，非用户负载）；cpu2 `userspace` 定频 2.2GHz 已确认；磁盘余 31G |
| k3-p213 / 214 | 213 有负载；214 Jenkins Spark 满载（load 27）→ **只用 212**，每次测量前复查 |
| 板上编译器 | gcc 15.2.0，`-march=rv64gcv_zvbb_zvbc_zvkb_zvkg_zvkned_zvknha_zvknhb_zvksed_zvksh_zvfh` 编译通过 |
| 板上 cmake | **缺失** → `python3 -m pip install --user cmake`（Python 3.14 + pip 25.1 可用）；asm overlay 本身走 make/link_rules.mk |
| 本地交叉 GCC | `~/riscv_toolchain/toolchain/bin/riscv64-unknown-linux-gnu-gcc`（Xuantie 14.1.1），仅用于快速编译冒烟，不出正式产物 |
| 本地 QEMU | `~/riscv_toolchain/qemu/bin/qemu-riscv64`（玄铁 8.2.94，zhijiang CPU），user-mode 必须 `-r 6.8.5`（host kernel 5.4 hwprobe 禁用 ext_v）；用于 VLEN 128/256/512/1024 正确性矩阵交叉验证。**zhijiang 的 zvk* 覆盖待验证**，缺项时该内核以 K3 为准 |
| 仓库同步 | rsync 工作树到板上（如 `~/zny-test/NGCC-PQForge/`），构建收据所需源哈希在板上生成 |

## 2. Phase 0：基础设施接线（先于任何候选优化）

现状：CMake 已把 riscv64 的 `PQFORGE_OPT_SOURCE` 指向本目录（CMakeLists.txt:18–28），但选择/构建/发布链路全部硬编码 aarch64。

1. **`tools/build_selection.py`**（~109–111 行）：manifest 路径泛化为 `ngcc-opt-${arch}/<id>/implementation.json`，放行 rva23 的 asm 后端。
2. **新建 `tools/rva23_optimization.py`**（移植 `arm_optimization.py`）：host 检测 riscv64、CC=gcc（板上原生）、
   march 按需 `rv64gcv_zvbb_zvbc_zvkb_zvkned[_zvknha_zvknhb|_zvksed]`、BACKEND=`RVA23_Assembly`；
   复用 PQF_REMOVE/PQF_ADD/PQF_INC/PQF_DEFS overlay 钩子、符号链接隔离工作区、build receipt（输入 SHA-256/命令/源码快照/host）。
3. **CMakeLists.txt** asm 分支按架构分发对应工具；**`tools/performance.py`** `assembly_jobs()` 解除 `from arm_optimization import BACKEND` 硬编码。
4. **发布门槛适配**：`tools/generate_performance_comparison.py` `measured_target()` 现要求 `isa_profile: "RVA23U64"`。
   最小改动：接受 K3 实测证据（完整 ISA 字符串 + 显式 deviations 清单：无 Zacas/Zabha），本目录 README 同步声明"目标目录 rva23、实测平台 K3（RVA23U64 子集）"。保持可审计，不放松哈希/收据校验。
5. **板上环境**：rsync 仓库、pip 装 cmake、`build_ngcc.py` 冒烟构建 1 个 reference + `ngcc_kat` 回放，确认基线管线可用；检查 `perf_event_paranoid`（perf stat 可用性）。
6. **差分/测量工具移植**：`benchmark_rva23_optimization.py`（参数化 arm 版：--qualify、30 样本×3 批次、配对 scalar 对照）；`api-parity.c` 模板直接复用。
7. **管线演练**：选 1 个最小候选（建议 sign-02 BiT 单参数或 hash-33 Thunder）走通"overlay 构建 → ctest → KAT 双侧 → api-parity → 配对测量 → 证据归档"全链路。演练产物标注 pipeline-shakedown，不计入优化成果。

**M0 交付**：上述工具改动 + 1 个端到端演练证据目录。

## 3. 候选优先级（119 个 NGCC 候选，按 K3 实际扩展修订）

### P1 首批（3 个，模板最全、RVV 匹配度最高）
| 候选 | 热点内核 | RVV 命中点 | 模板 |
|---|---|---|---|
| **kem-35 Scloud+** | 非结构化 LWE 矩阵×向量 mod 2^10 | 16-bit `vwmaccu`  widening 乘累加 | avx2 + neon 双模板，ref 内核分离干净（matrix/sample/fips202x4/aes/sm3） |
| **sign-31 TSUOV** | GF(256) 张量 UOV 求值 = 字节点积 | `vwaddu/vwmaccu`，GF 乘可探 zvbc | aarch64 `asm/dot4.S`（最近提交 3cc53fcb） |
| **kem-01 Aigis-Enc+** | Kyber 型 NTT q=3329 | 16-bit Barrett/Montgomery 蝶形 | `ntt_exact.S/karatsuba/vector.S`；NTT 内核与 sign-01 复用 |

### P2 第二批（4 个）
- **sign-01 Aigis-Sig+**（Dilithium 型）：NTT + Keccak + 稀疏乘 + 采样，四模板，复用 P1 NTT 内核。
- **sign-02 BiT**：q=7681 Montgomery 蝶形，`butterfly.S/butterfly256.S` 模板（f6ebdf43）。
- **kem-26 NSS-HQC**：GF(2) 稀疏×稠密多项式乘 → **zvbc vclmul 直接命中**；aarch64 HQC-512 keygen 925× 先例，空间巨大。
- **hash-35 Wish + hash-22 Pavelor**：宽 AES 轮 → **zvkned vaesem/vaesef**；aarch64 已 72×。

### P3 第三批（择机）
- **sign-33 VDOO**（F2 三层，binary_field.S，zvbc；参考 sign 43s 重量级）
- **kem-20 MAMBA-Frost**（Frodo 型矩阵乘 + zvkned AES；9.2 万行，先裁剪热点）
- **sign-34 YuanYang.DSA**（Falcon 型 NTRU-GPV NTT，共享内核）
- **sign-19 Phoenix**（Keccak-f1600，ρ 步 zvbb vror；有融合内核提交 52ab82af）
- **sign-05 Chinith / sign-13 GreatWall**（SM4 核心 → **zvksed 直接命中**，因 K3 实测有该扩展，从旧"避开"名单升级为候选）

### 避开（及原因）
- 同源系 sign-25/26/27、kem-31、kex-08：GMP 大整数标量运算，RVV 收益差。
- kem-32 QCTM：Goppa 译码不规则、无 aarch64 模板（参考 keygen 187s 虽重但 ROI 差）。
- kem-38/sign-32 UVW、TRINE-512：`metadata/ngcc/performance-policy.json` 明确排除。
- kex-02/03/05/09：KEM 组合协议壳，优化应落在底层 KEM。
- 亚毫秒轻量级（kem-08/09/13 等）：ROI 低，后置。

## 4. 单候选标准工作流（7 步，提交采用源码与精简证据）

1. **基线画像**：K3 原生 reference 构建；perf record（权限允许时）或计时分解定位热点；`performance.py baseline --id <id> --parameter <p> --samples 30` 留基线。
2. **内核设计**：对照 aarch64 asm 模板 + jdk-pqc RVV 经验（Montgomery 5 指令归约、逐层"连续 vs gather"生成期决策、字节平面避免非对齐访存、寄存器别名显式独立 tmp）。
   尽量写 VLEN 无关代码（vsetvli 驱动）；必须假设 VLEN=256 处在 implementation.json/README 显式声明。**不依赖 Zacas/Zabha**。
3. **overlay 实现**：`vendor/ngcc-opt-rva23/<id>/{implementation.json, asm/*.S, glue/*.c}`，NGCC 原接口不变，replace 映射按参数 overrides。
4. **构建**：K3 原生 `rva23_optimization.py build` → build receipt（全部输入 SHA-256、编译命令、源码快照、host 信息）。
5. **正确性**（全过才算数）：
   - ctest `assembly_<id>` 用例；
   - `test_ngcc_kats.py` 全参数 KAT 回放，candidate/installed 双侧生成向量一致（`--kat-sha kat.sha256` 冻结清单）；
   - api-parity 差分：dlopen 基线/候选两 .so，同种子逐调用比对**全部导出 API** 输出字节 + DRNG 状态 + 0xA5 guard 哨兵；整数/算术 oracle；
   - 签名类加改消息拒绝、KEM 加共享秘密比较（docs/zh/ngcc.md）；
   - 可选交叉验证：本地玄铁 QEMU zhijiang VLEN 128/256/512/1024 矩阵（`-r 6.8.5`）。
6. **性能**：配对测量 `--qualify`，30 样本×3 批次，每变体独立进程、AB/BA 交替、`taskset -c 2` 绑核、测前核验 2.2GHz；
   端到端（KEM keygen+encaps+decaps / 签名 keygen+sign+verify / 哈希 API）+ 分 API 报告；短/中/长输入分开；
   向量化固定开销测小输入盈亏平衡点，必要时设尺寸门槛（base64 教训：24B 负收益→48B 门槛）。
   **指令数少 ≠ 更快**：perf stat cycles/instructions 验 CPI（array-hash 教训：指令 0.72× 但 CPI 1.38→1.93 净负收益）。
   <2.5× 时迭代或如实记负结果。
7. **发布**：仓库保留采用的 overlay 源码、最终 `comparison.csv`（backend=RVA23_Assembly）及精简 README 中的 K3/工具链/ISA/VLEN 条件说明。
   精简证据按 `evidence/<候选 ID>/` 组织，每算法总文件大小最多 100 KB（100,000 字节，所有参数和子目录合计），通过 `tools/check_evidence_size.py` 后发布。
   原始样本、完整 KAT、源码与二进制快照、逐命令收据、未采纳尝试和前序归档保存在工作区外缓存；参考结果 `benchmarks/ngcc/rva23/` 独立保存。

## 5. 风险与对策

| 风险 | 对策 |
|---|---|
| 板卡共享被占 | 只用 212；**每次测量前查有没有别人的高负载进程，有则等待**（绑核不隔离内存带宽/LLC）；详见第 9.2 节 |
| RVA23U64 发布门槛 vs K3 缺 Zacas/Zabha | Phase 0.4 最小适配 + 证据如实记录差异清单，README 显式声明 |
| 板上无 cmake | pip --user 安装；asm 管线本身 make 驱动，ctest 才需 cmake |
| zhijiang QEMU zvk* 覆盖未知 | Phase 0 验证；缺项内核正确性以 K3 为准，QEMU 仅跑覆盖到的 VLEN 矩阵 |
| perf 权限受限 | 查 perf_event_paranoid；不可用时退化为计时分解 + 静态指令数估算，结论标注证据强度 |
| 大候选（Frost 9.2 万行） | 先热点裁剪，只 overlay 热点文件；无效则降级/跳过并归档原因 |
| 拒绝采样类工作量不齐 | 固定 ngcc_seed，基线/候选同种子同 DRNG，保证采样路径一致 |

## 6. 里程碑

- **M0**：基础设施接线 + 管线演练（1 个最小候选端到端）。
- **M1**：P1 三候选（Scloud+、TSUOV、Aigis-Enc+）达标归档，comparison.csv 首批数据。
- **M2**：P2 四候选（Aigis-Sig+、BiT、NSS-HQC、Wish/Pavelor）。
- **M3**：P3 择机 + 完整 comparison.csv 与精简说明。

每里程碑交付：当前采用 overlay 代码、最终 comparison 更新和必要说明，确认后提交。完整验证材料留在工作区外缓存。

## 7. 已测量并排除的尝试（负结果，如实归档）

下列尝试均在 K3 真机 cpu2 上按配对流程实测，未达 2.5× 及格线或为净负收益，**不采用**。
源码与原始样本留在工作区外缓存 `~/pqf-rva23-rejected/`、`~/pqf-rva23-evidence/`。

| 候选 / 尝试 | 实测端到端 | 结论与原因 |
|---|---|---|
| hash-16 LLH-256 / LLH-512：24 词全寄存器驻留标量置换（chi 用 4 个 scratch、线性层用奇偶校验 X=A^B^C^D 原地异或、4 个 6-循环置换与 SIGMA 旋转融合、按轮全展开折叠 RC） | 1.384× / 1.266× | 差分 501 例全过，但每轮约 152 条指令、IPC≈2.2，参考本身仅约 97 周期/轮。指令数已接近该结构的下界；RVV 路线被混合层的跨 lane 依赖堵死（m4 gather 实测约 43 周期、m8 约 146 周期）。LLH-768/1024 状态 288/384 字节，根本放不进 GPR。 |
| sign-34 YuanYang.DSA：共享硬件 SM3 接入 auxfunc.c | 1.002–1.015× | SM3 不在其哈希 API 热点上。 |
| sign-34 YuanYang.DSA：再把 drng.c 中同契约的第二份 sm3_bit_compress 一并接入 | 1.088–1.161×（sign 1.24–1.26×、verify 1.54–1.60×、keygen 1.00–1.08×） | 仍低于及格线。perf 画像（yuanyang-2048 基线）：keygen 占端到端主体，其开销是软件大整数库（bigint_mul_quadratic 21.5%、bigint_fast_normalize* 14.7%、bigint_add/sub/mul_scalar 约 5%）+ 浮点 FFT（sincosf32x 5.0%、llrintf32x 1.4%）+ NTT 约 15%，sm3_bit_compress 仅 11.2%。按 Amdahl，即使大整数快 3×，端到端上限约 1.4×。 |
| hash-21/28/29/34 等：drng.c 中的 SM3 接入 | 0.85–1.10× | 这些候选的 SM3 只服务于 DRNG，不在哈希路径上，接入纯属开销。 |
| sign-02 BiT：共享硬件 SM3 | 0.993–1.001× | 同上，SM3 非热点。 |
| XRH：sbox 表达式树重算以消除 spill | 0.64× | 重算约 45 op/组 vs 原约 25 op，比参考的 L1 驻留 spill 更贵。**"消除 spill" 不等于更快**。 |
| WChain：逐轮汇编内核 | 0.919× | 每轮 call/ret + callee-saved  spill 破坏了 gcc 的跨轮寄存器驻留。 |
| Cuishen：融合轮内核 | 1.255× | 200 块 oracle 全过但收益不足。 |
| Cuishen：key_schedule 指针化 | 0.856–0.914× | 破坏 gcc 寄存器提升，且 sizeof(m) 由 16 变 8。 |
| Neulaser：以 2^32−5 折叠消除除法 | 0.996–1.075× | 200 万随机 uint64 验证等价，但参考的除法本就不是瓶颈。 |
| ZC-1280/1536：RVV m8 gather 置换 | 0.05× / 0.52× | gather 代价随 LMUL 而非 vl 增长；改为标量寄存器驻留后 1536 达 5.5–8.9×（已采用）。 |
| Eijen：m8 gather + m2/m8 频繁 vsetvli | 1.15× | 改为 m2 双 bank（sigma 每个位置向量恰好来自另一个）后 2.54–2.60×（已采用）。 |
| DTRU-Prime | 0.996× | 无收益。 |
| kex-06 `pqf_nike_conv64_acc`：把 b 拆成 2 条 m2 / 4 条 m1 互不重叠链以隐藏 load-to-use 延迟 | 0.94× / 0.85×（链拆分）；m4 展开 8 次仅 1.02× | 微基准（200000 次/变体，cpu2，全部先过 4096 MAC 正确性）：m4 单链 1343 周期/块，m2 双链 1425，m1 四链 1592，m4 展开 4 次 1323、展开 8 次 1316。该内核是**吞吐受限而非延迟受限**，缩小 LMUL 只会增加指令数。0.321 周期/MAC 已接近 m4 每拍 4 beat 的下界，无实质优化点。 |

**方法论沉淀**：收益大的场景是参考本身 spill/访存受限（MoFang 1059 周期/轮 → 12.7×、ZC-1536 586 → 8.9×）；
若参考已被 gcc 编译到 IPC 2.5–3.8（Cuishen 27 周期/轮、ZC-1280 51 周期/轮、LLH 约 97 周期/轮），则标量重写空间很小。

## 8. 覆盖面审计（按模块而非实例名）

参数覆盖必须按 **`.so` 模块路径**判定，不能按实例名：`performance.json` 里存在同一模块挂多个实例名的情况（如 `MITO_1_128` 与 `Mito-1-128`、`UVW_KEM_128`、`NEV_AKE_*_ICCS`），也有**一个实例名对应多个模块**的情况（kem-40 的 `YuanYang-KEM` 同时对应 yuanyang-512/1024/2048 三个模块）。按实例名比对会产生大量假缺口。

审计口径：`已覆盖模块 = {CSV 参数经 instance→module 映射得到的模块}`，缺口 = 该候选全部模块 − 已覆盖模块。另需单独比对 `implementation.json` 的 `parameters` 与 CSV 已发布参数——**配置已声明但从未发布**是一类独立缺口，只需构建+确认+发布，无需新代码。

### 已关闭

| 候选 | 新增模块 | 做法 |
|---|---:|---|
| kex-03 CreTAKE | 19 | 25 个实例的协议层 auxfunc.c/drng.c 规范化后逐字节相同，一对胶水经 `default.replace` 覆盖全部；推翻旧证据"K2S/S2K/S2S libc-bound 不纳入"的判断 |
| hash-18 MEGASCON | 6 | XOF 源文件与普通参数的首个实质差异在置换之后，直接施加同一变换（2 个声明 + 3 标量调用换 2 asm 调用） |
| hash-33 Thunder | 3 | 三个 XOF 共用一份实例文件，置换段与 Thunder-512 逐行相同，拼接已验证置换段 + XOF 自己的尾部 |

### 假缺口（无需处理）

kem-40（一个实例名对应 3 个已覆盖模块）、kem-23、kem-33、kem-38、hash-14、hash-19、kex-07、sign-07 的部分"缺口"均为实例别名。

### 受阻：板上找不到与已发布 sha 匹配的参考模块

hash-07 Dragon（6 个模块全不匹配，in-tree 重建产物亦不同）、sign-14 Lynxer、kem-38 UVW、sign-29 Tins512。
**不得用不匹配的基线配对，也不得为此改动 `performance.json`**；hash-07 的 XOF 胶水已准备好但已回退。

### 仍需新内核

hash-11 Garnet（7：`Garnet_768.c`/`Garnet_1024.c` 与 4 个容量变体各自独立，且 dispatch 按 digest_len_bits 选择，替换 `Garnet_512.c` 对 768/1024 实例无效）、sign-05 的 ublockith/vistrutith（6：与已覆盖的 sm4th 不同算法）、kem-12 CTL-257-512 / CTL-769-1024（2：`ntru_solver.c` 的常数是逐参数推导的）。

### 已实测排除

kem-14 DTRU-Prime：0.996×，无收益。

## 9. 待办：把内存/尺寸采集移植到 RVA23

aarch64 侧已补充堆工作空间、存活堆、栈水位、RSS 与输出尺寸实测（`benchmarks/ngcc/memory/aarch64/`、`benchmarks/ngcc-opt-aarch64/memory/`，589 行合并大表）。**RVA23 侧目前没有对应数据**，需移植。

已勘明的阻碍：

- `tools/memory.py` 是 **macOS ARM64 专用**：约 416 行处硬校验 `platform.system() != "Darwin" or platform.machine() not in ("arm64","aarch64")`；用 `clang -dynamiclib` 构建探针；约 163 行 glob 的是 `vendor/ngcc-opt-aarch64/*/implementation.json`。
- `tools/memory/heap_darwin.c`（129 行）走 macOS malloc  introspection → 需 Linux/glibc 等价实现（`mallinfo2` / `malloc_info`）来取堆工作空间与存活堆。
- `tools/memory/stack_arm64.S`（18 行）是 ARM64 栈水位探针 → 需 RISC-V 版本。
- `tools/memory/rss_calibration.c`（18 行）用 `getrusage`，可移植，但 **`ru_maxrss` 在 macOS 是字节、Linux 是 KB**，单位必须显式处理。
- `tools/memory/runner.c`（248 行）预计大部分可移植，需审计。
- `tools/generate_memory_comparison.py` 的 `--target` 默认 aarch64，且生成的 README/链接文本里**硬编码了 aarch64 路径**（约 285–306 行），需改为按 target 生成。

交付物：`benchmarks/ngcc/memory/rva23/` 与 `benchmarks/ngcc-opt-rva23/memory/`，含 modules/operations/sizes/samples/statuses/summary/comparison/environment 与双语 README，并按 aarch64 同样方式接入根 README 与 overview 导航。

测量纪律：只用 k3-p212、cpu2 绑核、无并发负载、每配置走完整验证流程、超时如实记录不隐藏。

**必须写明的口径差异**：aarch64 数据采于 macOS（M4 Pro，Apple 分配器），RVA23 将是 K3 上的 Linux/glibc。堆、栈、RSS 的语义随操作系统与分配器不同，**两平台的内存数字不可直接比较**；两侧 README 与 `environment.json` 都要写清平台与分配器依据。

### 9.1 并行采集方案（已核对板子实况）

三个量都是**进程私有**的——heap 走本进程 mmap 的 malloc 记录表、stack 走私有 `mmap` 的 128 MiB 栈、RSS 取 `getrusage(RUSAGE_SELF)`——所以多进程并行**不会互相污染数值**，而内存采集本身不需要计时准确。可以 4 进程各绑一核并行。

k3-p212 实测：

- **无 NUMA**（单 socket）。真正的拓扑陷阱是**异构双簇**：`cpu0–7 = X100 @2.2GHz`，`cpu8–15 = A100 @1.8GHz`。**绝不可混簇**。
- **`vq0` 在 cpu6、`vq1` 在 cpu7**（即那 two 个 D 态内核线程）；cpu7 的中断计数约 939M，而 cpu0–6 约 255–380M。
- 因此**不要用 cpu6/cpu7**，并避开 cpu1（lgx）。推荐 **2/3/4/5**；若要给计时留着 cpu2，则用 **0/3/4/5**。

必须的护栏：

- `memory.py` 的 `timeout_plan` 从计时 CSV 推算预算；4 路带宽争用会拉长墙钟，**把本可跑完的配置判成 `timeout` 就是数据丢失**。超时预算至少按并行度放大（建议更宽），或改用 CPU 时间判定。
- 并行度与核分配写入 `environment.json`，保证可审计。
- stack 模式每进程涂满约 128 MiB（4 并发约 512 MiB 常驻；板子可用约 29 GB），是主要带宽消耗源——**stack 模式的并行度可低于 heap/RSS 模式**。
- **绝不与计时运行重叠**：即使计时进程绑核，带宽争用照样让 cpu2 计时失真。内存采集单独排期。
- `worker_threads` 保持 1：glibc 多线程会开 per-thread arena，直接改变 heap 指标。

另需移植的 macOS 专有 API：`runner.c` 用的 `pthread_get_stackaddr_np` / `pthread_get_stacksize_np` 在 Linux 上不存在，需换 `pthread_getattr_np` + `pthread_attr_getstack`。

### 9.2 测量前置检查(强制)

**每次上板测量前,先查 212 上有没有别人的高负载进程;有就等待,不要开测。** 绑核只保证自己不被调度到别的核,
**不能隔离共享的内存带宽、LLC 和内存控制器**——别人在别的核上跑满,照样让本机计时失真。

前置检查命令(在 k3-p212 上执行):

```sh
uptime                                                        # 负载趋势
ps -eo user,pcpu,pmem,etime,comm --sort=-pcpu | awk 'NR>1 && $2>5'   # 谁在吃 CPU
ps -eo user,pcpu --no-headers | awk '{n[$1]++;c[$1]+=$2} END{for(u in n) printf "%-12s %3d %6.1f%%\n",u,n[u],c[u]}' | sort -k3 -rn
ps -eo pid,user,stat,pcpu,comm | awk '$3 ~ /^[RD]/ && $4>5'    # R/D 态高占用
```

判定与处置:

- 只有自己的测量进程 + 系统守护进程(0% CPU)→ 可以开测。
- 出现**其他用户**(如 lgx)的高占用进程,或不明高负载 → **等待**,周期性复查,不要抢占、不要 kill 别人的进程。
- `vq0`/`vq1` 两个内核 D 态线程常驻(cpu6/cpu7),会给 uptime 贡献约 2.5 的负载,**属已知背景,不算占用**;
  但它们所在核不要用于测量或并行采集。
- 负载数字本身不足以判断:必须看**是谁的进程**。 uptime 高而全是自己的测量进程,是正常的。

本规则同样适用于并行内存采集(见 9.1):并行只放大带宽争用,前置检查更不可省。
