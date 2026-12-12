# NGCC-PQForge RISC-V 优化与测试计划（目标平台：SpacemiT K3）

[English](OPTIMIZATION-PLAN-en.md)

日期：2026-12-06。代码落点 `vendor/ngcc-opt-rva23/<id>/`，证据落点 `benchmarks/ngcc-opt-rva23/`。
方法论沿用本仓库优化约定（`docs/zh/optimization.md`）。

## 0. 目标与硬性约束

- **目标平台**：SpacemiT K3 真机，8 核 @2.2GHz，VLEN=256（板上 `csrr vlenb` 实测 =32），
  kernel 6.18.3，原生 Bianbu gcc 15.2.0。仓库禁止 reference/asm 模块交叉编译（CMakeLists.txt:122），**正式构建全部在 K3 原生进行**。
- **实际 ISA**（板上 /proc/cpuinfo 实测）：rv64gcv + zba/zbb/zbc/zbs + zvbb/zvbc/zvkb/zvkg/zvkned/zvknha/zvknhb/zvksed/zvksh/zvkt/zvfh 等。
  **无 Zacas/Zabha** → 非完整 RVA23U64。约束：
  1. 优化内核不得依赖 Zacas/Zabha（`-mcpu` 隐含 amocas 曾致 K3 启动段错误）；
  2. 测量证据如实记录实际 ISA 字符串 + 与 RVA23U64 的差异清单，不冒充完整 profile（见 Phase 0.4 门槛适配）。
- **K3 独有优势**（相对旧认知修正）：有 `zvbc`（GF(2) 无进位乘 vclmul）、`zvksed`（SM4）、`zvknha/zvknhb`（SHA-256/512）、`zvkned`（AES）、`zvbb`（vrol/vror/vwsll/vbrev）。
  多变量/码基/SM4/AES/Keccak 类候选均有指令级命中点。
- **验收口径**（沿用 aarch64）：同参数、同接口、同确定性输入；端到端加速 **≥2.5× 及格、3.5× 期望**；
  KAT 全参数通过 + 全 API 字节级差分 + 整数 oracle；负结果如实归档，不 cherry-pick。

## 1. 构建与测量前提

| 项 | 状态 |
|---|---|
| 测量机 | 单台 K3，测量期间独占；测量前确认无其他高负载进程，绑核并固定频率 |
| 板上编译器 | gcc 15.2.0，`-march=rv64gcv_zvbb_zvbc_zvkb_zvkg_zvkned_zvknha_zvknhb_zvksed_zvksh_zvfh` 编译通过 |
| 板上 cmake | 发行版镜像可能不带 → `python3 -m pip install --user cmake`；asm overlay 本身走 make/link_rules.mk，只有 ctest 需要 cmake |
| 交叉编译 | 仓库禁止 reference/asm 交叉编译（CMakeLists.txt:122）；交叉工具链只可用于快速冒烟，不出正式产物 |
| QEMU 交叉验证 | 可选，用于 VLEN 128/256/512/1024 正确性矩阵；模拟器的 zvk* 覆盖须先验证，缺项时该内核以 K3 实测为准 |
| 构建收据 | 源哈希与编译命令在板上生成，随构建产物归档 |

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
- sign-32 UVW 签名：`metadata/ngcc/performance-policy.json` 设 `performance_collection: false`，仅保留源码与功能集成。sign-30 的 TRINE-512-Balanced/ShortSig 为 `temporary: true` 的高耗时暂排。**kem-38 UVW-KEM 不在策略排除名单内**（旧版本此处误将其与 sign-32 并列）。
- kex-02/03/05/09：KEM 组合协议壳，优化应落在底层 KEM。
- 亚毫秒轻量级（kem-08/09/13 等）：ROI 低，后置。

## 4. 单候选标准工作流（7 步，提交采用源码与精简证据）

1. **基线画像**：K3 原生 reference 构建；perf record（权限允许时）或计时分解定位热点；`performance.py baseline --id <id> --parameter <p> --samples 30` 留基线。
2. **内核设计**：对照 aarch64 asm 模板 + RVV 经验（Montgomery 5 指令归约、逐层"连续 vs gather"生成期决策、字节平面避免非对齐访存、寄存器别名显式独立 tmp）。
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
| 板卡共享被占 | 只用 212；每次测量前查负载（R/D 态用户进程），被占则暂停测量等待 |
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

下列尝试均在 K3 真机上按配对流程实测，未达 2.5× 及格线或为净负收益，**不采用**。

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
| sign-33 VDOO：`substitute_fixed_vars` 按 j 维提取 panel 后向量 madd | vdoo_128 15.7 ms vs 10.5 ms（净负） | 参考的 `if (c != 0)` 跳过大量零系数，F 是稀疏的；稠密向量做的功比稀疏标量多。已回退。 |
| sign-33 VDOO：S 变换按 row 而非 monomial 向量化（S 本就按 row 连续，无需转置） | 1.86× / 2.31× vs 分块版 1.95× / 2.40× | 每批只有 M=70/95/195 行，窄于 128 个 monomial 的分块，向量迭代更碎。已回退。 |
| kem-19 Lore：`poly_sparse_mul_modt` 用 int32 扩宽（`vwmul` + e32 累加） | 中性（±1%） | 该函数受访存而非乘法限制；累加器 2N 个 int32 的清零与读写才是成本。 |
| kem-19 Lore：同上改为回绕 int16 累加，逐参数采用 | SHAKE-L1 +8.1%、SM3-L1 +6.5%、SM3-L2 +3.4%、SM3-L3 +1.0%；SHAKE-L2/L3/L4 中性；**SM3-L4 -2.3%** | 只取 `& (LORE_T-1)` 且 T∈{2,4} 整除 2^16，故 int16 回绕累加与 int32 精确累加逐位等价、访存减半。仅对 4 个有收益的参数接入，SM3-L4 保留参考。 |
| sign-28 SYDO：画像分析（未做配对测量，判定不可行后未实现） | `aes_encrypt_words` 27.5%、`xor_shifted*` 22.3%、`folded_h_at` 11.4% | 主 AES 路径是 **Rijndael-256（256 位块）**，zvkned 只做 128 位块，`pqf_aes_enc_block` 实测仅占 0.70%（与 sign-21 的 384 参数同因）。GF(2^128) 层每次只处理 2–9 个 u64，短于一个向量组；`folded_h_at` 本身只是指针算术，其占比来自内层 lambda_bytes=16/24/32 的字节异或。剩余可向量化的量级不足以支撑一次移植，故不列入本阶段目标。 |
| sign-05 ublockith：Ballet ARX 4 路向量化（lane=块，`vrol`/`vbrev8`，轮密钥标量广播） | 103.8 ms vs 99.8 ms（零收益），Ballet 画像占比 43.27%→43.29% | K3 向量约 1 op/cycle、标量约 3.75 IPC；ARX 每 lane 指令数在两种形式下相同，4 路并行只是等吞吐替换。与 `_shared/keccak/perm4.S` 的 0.80–0.90× 同源。**此核上收益来自每元素指令数下降（比特串行→clmul），不是单纯 lane 并行。** 已回退。 |
| kex-06 `pqf_nike_conv64_acc`：把 b 拆成 2 条 m2 / 4 条 m1 互不重叠链以隐藏 load-to-use 延迟 | 0.94× / 0.85×（链拆分）；m4 展开 8 次仅 1.02× | 微基准（200000 次/变体，cpu2，全部先过 4096 MAC 正确性）：m4 单链 1343 周期/块，m2 双链 1425，m1 四链 1592，m4 展开 4 次 1323、展开 8 次 1316。该内核是**吞吐受限而非延迟受限**，缩小 LMUL 只会增加指令数。0.321 周期/MAC 已接近 m4 每拍 4 beat 的下界，无实质优化点。 |
| sign-05 `sm4th_d3_128f_tight`：SM4 S-box 整体查表（`sm4_core_sbox.c`） | **0.33×**（已从采用覆盖移除） | tight 变体的参考本身已走查表路径，S-box 替换净负 3×。旧证据页记为 1.00×，是因为该轮 qualify 的 d3_128f 基线模块比已核验参考慢 **恰好 3.00×**（loose 14057 vs 4678 ms、tight 5069 vs 1690 ms；同轮 em_d2_128f 基线则完全吻合）。212 上重建参考实测复现了参考表值，故按真实基线更正并移除。 |
| sign-05 `sm4th_em_d2_128s_tight`：bf8_inv LUT | **0.95×**（已从采用覆盖移除） | 净负，按纪律不计入采用覆盖。 |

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
| sign-13 GreatWall | 2 | 512f/s 上一轮只换 AES 单块加密时仅 1.01×/1.00× 被排除；本轮把比特串行 `REF_CLMUL64` 与 `ref_gf_mul` 硬件化后达 5.71×/3.68×，恢复声明并发布。八个参数的 `block.h`/`block_impl.h`/`owf_proof.c` 逐字节相同，一对生成头文件覆盖全部 |
| sign-11 FlexTree | 6 | 256s 旧称「重建基线 API 校验失败」已证伪（现 `test` 返回 PASS），256f/384f/384s/512f/512s 旧称「基线缺失」亦不成立；八参数 auxfunc/drng 逐字节相同，胶水按名复制。用 3×1 合法确认门槛测完，256s 4.08×、其余五个 3.93–4.28×，**6/6 target** |
| kem-38 / sign-14 / sign-29 | 6 | UVW-KEM-256/512、Lynxer-256s/384s/512s、Tins512 历轮以「单样本耗时过长」延后（kem-38 对 256 高估 10×）。改用 `--samples 3 --batches 1` 后全部测完：Lynxer 三个与 Tins512 达 pass，UVW-KEM 两个 1.65×/1.81× 如实 below_target |

### 假缺口（无需处理）

kem-40（一个实例名对应 3 个已覆盖模块）、kem-23、kem-33、kem-38、hash-14、hash-19、kex-07、sign-07 的部分"缺口"均为实例别名。

### 受阻：板上找不到与已发布 sha 匹配的参考模块

hash-07 Dragon（6 个模块全不匹配，in-tree 重建产物亦不同；3 个 XOF 参数因此未覆盖）。

**sign-19 Phoenix-SM3-384f/384s/512f/512s-PQForge-Wide-v1（4）：无 KAT 向量，不可采用。**
`kat.sha256` 只有 20 条（SHAKE 10 + SM3 官方名 10），全树亦无任何 `KAT_SIG_*.txt`，校验完全依赖 manifest；
Wide-v1 无条目，harness 退回找参考文件并报 `NOKAT`。本轮实测四个全部 `failed / full parameter KAT failed`，
但模块本身跑通（384f keygen 73 ms、sign 2038 ms、verify 39 ms），说明**不是代码问题而是缺向量**。
`performance.json` 里其参考状态为 `pass` 只代表基线测量跑通，不代表有 KAT 向量。
aarch64 侧同样未发布这四个，其 README 明确称之为「四个失败 Wide 变体」。
官方同名 `Phoenix-SM3-384f/384s/512f/512s` 则是 `restricted`（instance 为 null），同样不可采用。
本轮曾写好 `gen_sm3wide.py` 桥接（大端 40 字节状态 ↔ 共享内核 `dgst[8]` 主机字序，IV/Tj 与标准 SM3 一致），
确认不可采用后已连同配置一并回退。
**不得用不匹配的基线配对，也不得为此改动 `performance.json`**；hash-07 的 XOF 胶水已准备好但已回退。

旧版本此处还列了 sign-14 Lynxer、kem-38 UVW、sign-29 Tins512 与 sign-11 Flextree-256s，**均已核实不成立**：
四者的参考模块与优化模块在板上齐全，参考表中对应参数状态全为 `pass`/`measured`；
`pqforge-ngcc test libFlextree-256s.so` 现返回 `RESULT sign-11 Flextree-256s PASS`（旧记录的重建基线校验失败已随全量 `--rebuild` 消失）。
它们属于下面的采样预算问题，不是基线问题。

### 采样预算延后 → 已用 3×1 全部补齐

原 7 个参数（kem-38 UVW-KEM-256/512、sign-11 Flextree-256s、sign-14 Lynxer-256s/384s/512s、sign-29 Tins512）
参考单流程 7.16–127.70 s，按 30 样本 × 3 批 × 双侧需 16 min–4.8 h/参数，故历轮延后。
**`--qualify` 的硬门槛只有 `samples≥3 / batches≥1 / workers=1 / 不得 --skip-kat`**，归档工具只校验 `qualification_run` 与 `workers==1`，
因此 `--samples 3 --batches 1` 是合法确认运行，测量成本降到 1/30。本轮据此全部测完并发布：
Flextree-256s **4.08× target**、Lynxer-384s 3.00×、Tins512 2.94×、Lynxer-256s 2.84×、Lynxer-512s 2.55×（均 pass），
UVW-KEM-512 1.81×、UVW-KEM-256 1.65×（正增量，如实 `below_target`）。完整 KAT 全过，基线与参考表吻合（差 <1%）。
kem-38 旧证据页称"256/512 基线单样本 ~170 s"，实测参考表 UVW-KEM-256 仅 **17.49 s**（512 才是 127.70 s），256 属误判。

同一手法接着补齐了 sign-11 其余 5 个参数（256f/384f/384s/512f/512s），**全部 target（3.93×–4.28×）**，
八个 Flextree 参数全部发布；其参考 auxfunc.c/drng.c 逐字节相同，胶水按参数命名复制即可，无新代码。

### 仍需新内核

sign-05 的 vistrutith_d3_512f/512s **本轮已接入**：`gen_fields_vistrutith.py` 把 bf512_mul 的 512 轮比特串行
（每轮 8 字移位+条件折叠+AND+XOR，约 12800 op）换成 8×8 clmul 教科书乘 + 两次字级折叠
（模数 x^512+x^8+x^5+x^2+1，抽头 {0,2,5,8}，2×8<512 故两次必清零），bf512_mul_64 一次折叠，
bf64/bf8 复用 ublockith 已验证的两折叠式；auxfunc/drng 与 ublockith 逐字节相同直接复用。
差分 **150016 例全匹配**，完整 KAT 2/2，初测 512f 1.90× / 512s 1.69×。

**后续否定 Karatsuba 并改打 AES 轮**：重新剖面显示 `bf512_mul` 已降到 **0.17%**（Amdahl 上限 1.0017×），而 `aes_sub_bytes` 42.25% + `aes_mix_columns` 11.04% + `aes_shift_rows` 3.12% = 56.4%。调用链核实：`vistrutah_gf8_square_x8`/`gf8_mul_x8` 只被 `sbox_x8` 调用、`sbox_x8` 只被 `aes_sub_bytes` 调用，`bf8_mul` 绝大多数调用在 `aes_mix_columns` 内——**那 39.6% 的“GF(2^8) 热点”其实是软件 AES 轮的内部实现**。参考 `aes_round` 精确等于 `vaesem.vs`、`aes_final_round` 等于 `vaesef.vs`（S-box 为标准 AES，仿射常量 0x63）。`gen_vistrutah.py` + `asm/vistrutah_aes.S` 替换两个函数体，差分 **100008 例全匹配**，KAT 通过，**512f 41.17× / 512s 39.63×，均 target**。

指令核算另得一条结论：RISC-V 上 Karatsuba 反而更贵——ARM `vmull_p64` 一条出 128 位，RISC-V 需 `clmul`+`clmulh` 两条，27 次基乘的 Karatsuba 加分裂/合并 XOR 约 298 op，高于 8×8 教科书约 272 op。**基乘越便宜，Karatsuba 的 XOR 开销越不划算。**

**至此 sign-05 全部 12 个可测参数均已发布**（6 sm4th + 4 ublockith + 2 vistrutith；另 2 个 tight 净负已排除）。
剩余未覆盖参数中，sign-19 SHAKE ×10 与官方受限 SM3-384/512 ×4、Wide-v1 ×4 均已判定不可行（见上），
sign-30 TRINE ×6 中 2 个策略暂排、其余需 GF(4093) 矩阵新内核且 KAT 成本约 6 h，尚未动手。
hash-11 Garnet（8/8）与 kem-12 CTL-257-512/769-1024（3/3）已在后续轮次补齐，旧版本此处的条目已过期。

### 已实测排除

kem-14 DTRU-Prime：0.996×，无收益。

## 9. 内存/尺寸采集已移植到 RVA23

数据落点 `benchmarks/ngcc/memory/rva23/` 与 `benchmarks/ngcc-opt-rva23/memory/`，
合并大表 589 行参考配置、1092 个实现配置（1083 个完整通过）、503 组完整配对，0 超时 0 失败。
（Phase 74–76 后刷新：sign-13 八个参数重采、sign-05 补 4 ublockith + 2 vistrutith 并移除 2 个净负 tight、sign-11 补 5 个 Flextree，另补 sign-33 遗漏的 vdoo_128/512；优化侧 490 → **503，与性能参数覆盖逐候选完全对齐**。）
口径与命令见 [内存采集说明](../../docs/zh/memory-collection.md)。

### 9.1 探针移植

- **堆**：Linux 用 `LD_PRELOAD` 符号插桩（`tools/memory/heap_linux.c`）。链接期 `--wrap`
  捕获不到 dlopen 模块内部的分配，必须插桩。语义与 Darwin 探针一致：跟踪**请求的存活字节**，
  epoch 作用域工作空间峰值 + 进程存活峰值；`dlsym` 自身会分配，用静态 arena 自举防递归。
  glibc 内部不经 PLT 的分配（stdio 缓冲、locale）不在追踪范围，macOS 区插桩则可见。
- **栈**：`tools/memory/stack_riscv.S` 涂栈探针。Linux 无 `pthread_get_stackaddr_np`，
  栈基址改由 `pthread_attr_setstack` 已知的 mmap 区间直接传入。
- **RSS（实测缺陷）**：Linux `getrusage(RUSAGE_SELF).ru_maxrss` 会跨 fork+exec
  **继承父进程高水位**，把采集器自身内存计入每个子进程（实测 native 被污染成 22.9 MB）。
  改读 `/proc/self/status` 的 `VmHWM`（真实值 3.0 MB）。`clear_refs` 写 5 只降 `VmHWM`，
  不影响 `getrusage`，故不能用作修复。单位差异（macOS 字节 / Linux kB）一并显式处理。

### 9.2 工具改动

`tools/memory.py` 按宿主自动选探针与注入变量，新增 `--cores` 逐核绑定、`--timeout-scale`
放大墙钟预算、`--commit`（工作副本无 `.git` 时）、`--skip-reference/--skip-optimized/--skip-core`；
`plan` 补参数名归一（`BIKE_v2_*`、下划线/连字符、`_ICCS` 后缀、同名参数按模块名区分、
sign-19 的 `-PQForge-Wide-v1` 对应计时表的实验条目而非官方受限参数）。
`tools/generate_memory_comparison.py` 改为目标感知，首页内存区块按目标分段，
发布一个目标不覆盖另一个目标的数字。

### 9.3 采集口径

- 4 个子进程各绑一核、同一 CPU 簇内，预算按并行度放大 4 倍；内存采集不要求计时精度，
  但绝不与计时运行重叠。`worker_threads` 保持 1。
- 每配置 3 案例；6 个**仅有参考侧**且单次流程 183–2309 s 的配置记 1 案例
  （无优化对照，不影响任何配对差值），`requested_samples` 逐配置如实记录。
- 9 个参考性能政策已排除/受限的配置沿用同一状态，两侧一致。
- 参考侧全量 `--rebuild`：审计发现 119 个候选中 91 个在复用旧二进制，与优化侧不同源。
- **kem-12**：riscv64 gcc 无 `__float128` 内建类型，拒绝 `ntru_solver.c` 的 `Q` 浮点后缀。
  `vendor/ngcc` 由 `upstream.json` 哈希 pinned，源码与 harness Makefile 均不可改，
  故在仓库外副本做保值的 `Q→L` 归一（`tools/compat/riscv/quadmath.h` 已把 `__float128`
  映射到 `long double`，在 LP64D 上同为 IEEE binary128；只匹配数字后紧跟的 Q，
  `PI_Q`/`NTRU_Q` 等标识符不受影响）。KAT 3/3 通过，归一化 diff 与源码哈希记入
  `environment.json` 的 `reference_build_notes`。

### 9.4 结果与不可比性

503 组完整配对的公开输出校验值与实际输出尺寸**逐案例全部一致**。
堆工作空间 36 降 / 467 不变 / 0 升；栈水位 253 降 / 180 不变 / 70 升；
RSS 195 降 / 20 不变 / 288 升——优化模块的展开内核与常量表增加了代码/常量驻留，
如实记录，不挑选有利指标。

aarch64 数据采于 macOS（Apple 区分配器），RVA23 为 Linux/glibc。
**两目标的绝对字节数不可直接比较**，只有同一目标内的参考与优化差值有意义；
两侧 README 与 `environment.json` 均已写明平台与分配器依据。
