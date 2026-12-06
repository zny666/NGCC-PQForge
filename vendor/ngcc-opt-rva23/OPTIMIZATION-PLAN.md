# NGCC-PQForge RISC-V 优化与测试计划（目标平台：SpacemiT K3）

日期：2026-12-06。代码落点 `vendor/ngcc-opt-rva23/<id>/`，证据落点 `benchmarks/ngcc-opt-rva23/`。
方法论沿用本仓库 aarch64 优化约定（`docs/arm-optimization.md`）与 jdk-pqc RISC-V 优化经验
（`~/jdk-pqc/results/deep-opt-20261204/优化方法与修复问题报告.md`）。

## 0. 目标与硬性约束

- **目标平台**：K3 真机 `k3-board1`（SSH 别名，密钥认证），8 核 @2.2GHz，VLEN=256（板上 `csrr vlenb` 实测 =32），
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
| k3-board1 | 空闲（load 2.0 来自内核 vq D 态线程，非用户负载）；cpu2 `userspace` 定频 2.2GHz 已确认；磁盘余 31G |
| k3-board2 / 214 | 213 有负载；214 Jenkins Spark 满载（load 27）→ **只用 212**，每次测量前复查 |
| 板上编译器 | gcc 15.2.0，`-march=rv64gcv_zvbb_zvbc_zvkb_zvkg_zvkned_zvknha_zvknhb_zvksed_zvksh_zvfh` 编译通过 |
| 板上 cmake | **缺失** → `python3 -m pip install --user cmake`（Python 3.14 + pip 25.1 可用）；asm overlay 本身走 make/link_rules.mk |
| 本地交叉 GCC | `~/riscv_toolchain/toolchain/bin/riscv64-unknown-linux-gnu-gcc`（Xuantie 14.1.1），仅用于快速编译冒烟，不出正式产物 |
| 本地 QEMU | `~/riscv_toolchain/qemu/bin/qemu-riscv64`（玄铁 8.2.94，zhijiang CPU），user-mode 必须 `-r 6.8.5`（host kernel 5.4 hwprobe 禁用 ext_v）；用于 VLEN 128/256/512/1024 正确性矩阵交叉验证。**zhijiang 的 zvk* 覆盖待验证**，缺项时该内核以 K3 为准 |
| 仓库同步 | rsync 工作树到板上（如 `~/<workdir>/NGCC-PQForge/`），构建收据所需源哈希在板上生成 |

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

## 4. 单候选标准工作流（7 步，每候选一个 git 提交含完整证据）

1. **基线画像**：K3 原生 reference 构建；perf record（权限允许时）或计时分解定位热点；`performance.py baseline --id <id> --parameter <p> --samples 30` 留基线。
2. **内核设计**：对照 aarch64 asm 模板 + jdk-pqc RVV 经验（Montgomery 5 指令归约、逐层"连续 vs gather"生成期决策、字节平面避免非对齐访存、寄存器别名显式独立 tmp）。
   尽量写 VLEN 无关代码（vsetvli 驱动）；必须假设 VLEN=256 处在 implementation.json/README 显式声明。**不依赖 Zacas/Zabha**。
3. **overlay 实现**：`vendor/ngcc-opt-rva23/<id>/{implementation.json, asm/*.S, glue/*.c}`，NGCC 原接口不变，replace 映射按参数 overrides。
4. **构建**：K3 原生 `rva23_optimization.py build` → build receipt（全部输入 SHA-256、编译命令、源码快照、host 信息）。
5. **正确性**（全过才算数）：
   - ctest `assembly_<id>` 用例；
   - `test_ngcc_kats.py` 全参数 KAT 回放，candidate/installed 双侧生成向量一致（`--kat-sha kat.sha256` 冻结清单）；
   - api-parity 差分：dlopen 基线/候选两 .so，同种子逐调用比对**全部导出 API** 输出字节 + DRNG 状态 + 0xA5 guard 哨兵；整数/算术 oracle；
   - 签名类加改消息拒绝、KEM 加共享秘密比较（docs/ngcc-kat-policy.md）；
   - 可选交叉验证：本地玄铁 QEMU zhijiang VLEN 128/256/512/1024 矩阵（`-r 6.8.5`）。
6. **性能**：配对测量 `--qualify`，30 样本×3 批次，每变体独立进程、AB/BA 交替、`taskset -c 2` 绑核、测前核验 2.2GHz；
   端到端（KEM keygen+encaps+decaps / 签名 keygen+sign+verify / 哈希 API）+ 分 API 报告；短/中/长输入分开；
   向量化固定开销测小输入盈亏平衡点，必要时设尺寸门槛（base64 教训：24B 负收益→48B 门槛）。
   **指令数少 ≠ 更快**：perf stat cycles/instructions 验 CPI（array-hash 教训：指令 0.72× 但 CPI 1.38→1.93 净负收益）。
   <2.5× 时迭代或如实记负结果。
7. **归档**：`benchmarks/ngcc-opt-rva23/evidence/<算法>/`（README、accepted-build.json、artifact-origins.json、manifest.json、
   generated-kat/{candidate,installed}/、lane/ 逐命令 command/exit/log 收据、api-parity.c、FINAL-BINDING.json、RESULT.md）；
   原始样本 `benchmarks/data/rva23/`、参考结果 `benchmarks/ngcc/rva23/`；汇总 `COMPARISON.md` + `comparison.csv`（backend=RVA23_Assembly，记录 K3/工具链/ISA/VLEN=256）。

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
- **M3**：P3 择机 + 总 COMPARISON.md 汇总报告。

每里程碑交付：overlay 代码 + 完整证据目录 + comparison 更新 + git 提交（单候选单提交，提交信息含加速比与证据路径，沿用 aarch64 提交风格）。