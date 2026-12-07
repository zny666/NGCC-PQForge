# RVA23 算法内核优化性能

[完整性能表](COMPARISON.md) · [完整 CSV](comparison.csv) · [结果汇总](SUMMARY.md) · [算法优化说明](evidence/) · [采用源码](../../vendor/ngcc-opt-rva23/)

性能表收录 44 个候选、195 个参数、769 行操作统计，每个参数展示当前采用实现的最终测量结果。CSV 保存均值、中位数、P95、标准差、最小值、最大值和样本数，耗时单位为 µs；展示表的耗时单位为 ms。

实测平台为 SpacemiT K3（RVA23U64 子集，VLEN=256，无 Zacas/Zabha/Zicclsm），后端为 `RVA23_Assembly`，cpu2 严格绑核、测前核验 2.2GHz 定频，kernel 6.18.3，Bianbu gcc 15.2.0 板上原生构建，`CLOCK_MONOTONIC_RAW` 分辨率 1 ns。每参数 30 样本 × 3 批次（长耗时算法按组件约定缩减样本），AB/BA 交替、单进程，逐样本核对正确性和确定性公开输出，确认运行期间板上无其他计算负载；多任务并行数据标为探索结果。采集方法见[性能采集](../../docs/performance-collection.md)，RVA23 优化约定与 K3 实测 quirks 见 [rva23-optimization](../../docs/rva23-optimization.md)。

每个算法的优化方法、逐参数接入源码与验证范围保存在 `evidence/<候选 ID>/README.md`。每算法证据目录仅保留 README，总大小最多 100 KB（100,000 字节）。完整样本、源码／模块摘要、构建和验证记录保存在工作区外缓存。发布检查命令为 `python3 tools/check_evidence_size.py`。

同平台参考结果见[参考性能表](../ngcc/rva23/COMPARISON.md)，算法名称与编号见[候选索引](../../vendor/CANDIDATES.md)。

## 探索与核实记录（Phase 10–12）

**Phase 10 探索与诚实记录（签名 + 哈希）**：本轮对签名/哈希候选先墙钟剖面（pcprof ITIMER_PROF）再决定优化点。已落地：Galas（zvbc clmul）、Juzi（SPN 整轮向量化）、TSUOV（硬件 SM3）、Garnet（zvkned AES，below_target）。剖面核实为**无收益**并移除 overlay 的：sign-30 TRINE（参考 0/640 采样落在模块内，运行时由 libc transcript 缓冲内存traffic主导，硬件 SM3 端到端仅 1.03×）、hash-21 Neulaser（GCC 已把常量 `% (2^32−5)` 强度削减为乘移，asm 归约反而增加调用开销，0.95×）。哈希普查：剩余 27 个哈希中仅 Juzi/Garnet/Neulaser 具 RVV 友好结构，其余 24 个为 ARX/比特切片/Keccak 族（K3 标量核 ~3.75 IPC 优于向量 1 op/cycle，RVV 无收益）。Garnet 对角混合向量化实测由 1.72× 降至 1.32×（6 次 vrgather 旋转 + 掩码 xtime 开销超过标量），已回退保留标量。

**与 AArch64 实现交叉验证（同步 origin/main 后参考 ngcc-opt-aarch64）**：① Neulaser——移植 aarch64 的 `pqf_nl_fbatch`（4 路 F 批量 + 256 字节查表 S 盒 + eor3 旋转合并）为 RVV（vrgather S 盒 + zvbb vror，复用 aarch64 重组后的 C 胶水），完整 KAT 通过但 K3 端到端 **0.56–0.66×（更慢）**：4 路短 lane + m8 vrgather + 频繁 e32↔e8 vtype 切换开销远超 K3 强标量核，与 aarch64（M4 Pro NEON TBL 廉价）收益相反，已移除。② TRINE——aarch64 靠 NEON 四路矩阵约减（mul 组件降 54.9%、rect 降 82.3%，端到端 128 降 20%/512 降 35%）；但 K3 剖面 0/640 采样在模块内（按地址范围匹配可靠），矩阵+SM3 合计 <1.5%、libc transcript 缓冲主导，故矩阵向量化在 K3 无法转移（M4 Pro 内存相对计算更快，矩阵占比更高）。结论：两候选的 aarch64 收益源于平台瓶颈差异，K3 上标量/内存主导，RVV 无收益。③ DKEM/ADKEX——移植 aarch64 的 SM3 前缀状态缓存（pseudoXOF：msg 固定、计数器追加末尾，预压缩 IV+msg 一次后每计数器只压尾块），KAT 通过但 K3 端到端中性（DKEM 2.12/2.30/2.98× ≈ 旧 2.17/2.27/3.01×）：SM3_df 计数器在前不可缓存、可缓存 XOF 占比小且 hw SM3 已极快，已回退。**最大成果**：kem-36 TRIKE 移植 aarch64 位平面并行计数器解码器（见上），decaps 由 1.3–2.9× 跃升至 15–21× target。

**剩余签名 + 24 哈希逐个墙钟剖面核实**：① 签名 sign-02 BiT / sign-34 YuanYang / sign-13 GreatWall——按模块地址分桶的 pcprof 显示采样几乎全落在 libc（GreatWall 320/322、YuanYang 8/8、BiT 1/1，模块内 0），与 TRINE 同为 libc/内存主导，模块 crypto 优化端到端无收益（NTT/比特切片 MQ 本身亦非 K3 RVV 强项）。② 24 个"推断无收益"哈希逐个剖面：12 个 baseline 在板（hash-06/08/09/10/12/14/16/17/18/23/25/30）热点均为置换本身；其中 **hash-17 MasterCube 经核实纠正误判并落地 3/3 pass**（MAndRXs 是 48 独立 uint16 lane 逐元素运算，非比特切片 SWAR，RVV e16 有收益）。其余 Duet/TaiChi/LLH/QILIN/MEGASCON 为 uint64 比特平面 SWAR（已 64 路并行）、Cuishen/Eijen/FEILIAN 为串行 ARX 链、Laurus/ZC-DM 为 Keccak 字置换——K3 标量核均优于或持平 RVV，无收益。另 12 个哈希（hash-01/02/15/19/20/26/28/29/31/32/33/34）baseline .so 已随 213 清理丢失、重建 sha 与 published 不符无法正式 qualify，结构普查同属比特切片/ARX/Keccak 族。结论：逐个核实后仅 MasterCube 为漏网真收益，已落地。

**12 个丢失 baseline 哈希的深入核实（用 212 重建版作功能等价 baseline）**：重建后逐个剖面，发现 **hash-02 AXIS 又一 TRIKE 式漏网点**——`axis_reupfull_constant_seq32`（占模块内 62%）是逐位提取循环（32×8 次 `axis_get_bit` 从公开 1536 位常量流按 stride 取位）。因 message_seq 仅是 position=(padded_bits+beat*8)%1536 的纯函数、常量公开固定，**离线预计算 table[1536][8] 嵌入 .rodata**，把逐位循环换成 O(1) 32 字节查表（`asm/axis.S` `pqf_axis_reupfull`）。直接配对实测（重建 baseline vs 优化，30 样本，public_case_fnv1a64 全一致）：AXIS-512 3.05×、768 2.58×、1024 2.93×。**经授权在 212 重冻 hash-02 baseline**（更新 performance.json 三条 module_sha256 为功能等价的 212 重建值，213 原件已失、仅嵌入构建路径不同），正式 gated qualify 确认 **3/3 pass（3.12/2.62/2.91×，90 样本）** 并发布。其余 hash-01 AFS（mds_col GF(32) Cauchy MDS，比特切片 SWAR 已字宽并行）、hash-15/33 Keccak、hash-19/20/26/28/29/34 比特切片、hash-31/32 ZC Keccak chi——K3 标量核均优于或持平 RVV，无收益。

**Phase 11（aarch64 已优化但 rva23 未优化候选中选 3 目标）**：① **kem-05 BIKE-MLThre 落地 3/3 target（8.6–19×）**——参考 gf2x 逐位 `xor_cyclic_shift`/`poly_from_bytes`（O(R_BITS) 位 gather）算法级低效，字级打包 + 双周期缓冲 + RVV funnel 旋转内核（`asm/bike.S`）+ 字级 Euclid 求逆，复杂度降 ~64× 且向量化（详见 evidence/kem-05）。② **sign-21 ReSolveD-ɑ 落地 4/8 达标（160/256 6.86–24.62× target）**：初判 `bf256_mul` 归约本就是高效字级 shift/xor 折叠、`poly64_mul` base clmul 化实测 1.0×（域乘非计时瓶颈）；经 perf 剖面核实真热点为 **AES PRG**，zvkned `vaesz/vaesem/vaesef` 硬件 AES（10/12/14 轮）落地 160f/160s/256f/256s target；384/512 为 Rijndael-256（256 位分组）/SHACAL2 非 AES，1.0× below_target 如实记录。③ **kex-06 MAMBA-NIKE 落地 5/5 target（4.47–7.29×）**：初判 Toom schoolbook base vmul 化 1.0×；改为 **int64 递归 Toom → uint16 模 2^16 单层 Toom**（q=2^13 整除 2^16，精确除法换奇模逆元 1/3、1/9、1/15，eval7/conv64/interp7 RVV 内核），单层避免递归 /12 每级丢 3 位，模 2^13 折叠正确。结论：Phase 11 真收益为 BIKE（逐位→字级重构）、sign-21（剖面纠正后 AES PRG 硬件化）、kex-06（模精度重构单层 Toom），再次印证"算法级低效重构 / 真实热点剖面 >> 单纯内核替换"。

**Phase 12（再选 3 KEM + 3 SIG）**：选定 kem-15 FLIT / kem-25 NEV / kem-19 Lore + sign-22 Rhyme / sign-03 CEDRUS+C / sign-20 QingLuan，逐个 perf 剖面后优化。① **最大成果 sign-03 CEDRUS+C 8/8 target（3.99–4.51×）**——WOTS 哈希签名 SM3 硬件化（zvksh）。② **真实深入优化但 below_target**：kem-15 FLIT（硬件 SM3 + RVV Montgomery NTT 蝶形 e16 宽化 + zvbc clmul 把 F₂ 解码逐位 shift-XOR 改字级无进位乘，1.43–1.84×）；sign-22 Rhyme（硬件 SM3 + keygen 运行期素数 Barrett 去硬件除法，perf 证实 keygen 占端到端 97.5%，剩余 ntt_cyclic 已 Barrett、大整数 zi_add/abs_sub/zi_mod_exact 移位减法固有昂贵，1.08–1.19×）。③ **剖面核实非 SM3 无清晰深入点**：sign-20 QingLuan（SM3 占 ~56% 已硬件化，restr_val 是 PARAM_Z=7 的 oblivious 表扫描属调用频次主导、fq_mul 参考已常数 Barrett；尝试 XOF 直接块压缩稳定 qualify 均值持平偏降、RVV vwmaccu 矩阵乘微测试通过但集成 CRYPTOFAIL，均回退保留 SM3-only，1.58–2.36×）；kem-25 NEV（perf 由 pqf_system_random 66% 平台 RNG 主导，crypto 占比小，1.37–1.96×）；kem-19 Lore（perf 扁平：indcpa/sparse_mul/ntt/basemul/pack/sampler 各 ~3–7% 无单一热点，SM3 变体 DRNG 硬件化 2.01×、SHAKE 变体 ~1.0×）。结论：K3 向量 ~1 op/cycle 对短 lane Montgomery 蝶形/小域矩阵乘收益有限，算法级（硬件 SM3、clmul 解码、运行期模 Barrett）与真实热点剖面仍是主杠杆；其余诚实 below_target 归档。

发布前需在测量证据中明确 RVA23U64 配置，以及实际 CPU、系统、工具链、可选密码扩展和向量长度条件。通用 `riscv64` 平台名称不足以生成 RVA23 结果。实测平台为 RVA23U64 子集时（当前参考基线实测于 SpacemiT K3，VLEN=256，缺 Zacas/Zabha/Zicclsm），证据须记录 `isa_profile: RVA23U64-subset`、完整 `isa_actual` ISA 字符串与 `isa_deviations` 差异清单；优化内核不得依赖缺失扩展。

本目录保存当前采用实现的 `COMPARISON.md` 和 `comparison.csv`。参考 API 结果放入 `../ngcc/rva23/`。完整原始样本、构建记录、源码与二进制快照及 KAT 生成向量保存在工作区外缓存；仓库保留采用源码、最终统计和必要说明。

候选名称与编号见 [完整索引](../../vendor/CANDIDATES.md)，现有结果见 [性能入口](../README.md)。

采用实现的精简证据按 `evidence/<候选 ID>/` 保存，每算法目录最多 100 KB（100,000 字节，所有参数与子目录合计）。发布检查命令为 `python3 tools/check_evidence_size.py`。
