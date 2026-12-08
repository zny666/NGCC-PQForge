# RVA23（K3 实测）参考基线数据质量

[English](data-quality-en.md)

## 测量平台

- 2× SpacemiT K3 Pico ITX（SSH：k3-board1、k3-board2），8 核 @2.2GHz，`userspace` 调频器，测量严格绑核 `--cpu 2`（执行前核验亲和性），测前核验 `scaling_cur_freq=2200000`。
- VLEN=256（板上 `csrr vlenb` 实测 =32）；kernel 6.18.3；原生 Bianbu gcc 15.2.0；参考模块以 `-O2` 默认 `-march=rv64gc` 构建（无 RVV 自动向量化，纯标量基线）。
- 实际 ISA 字符串与 RVA23U64 差异见 `performance.json` 的 `evidence.environment`（`isa_profile: RVA23U64-subset`，缺 Zacas/Zabha/Zicclsm；参考内核不依赖缺失扩展）。
- 计时器 `CLOCK_MONOTONIC_RAW`，分辨率 1 ns。
- k3-board3 因 Jenkins Spark 负载（load ~27）未使用；212/213 采集期间用户态空闲（load ~2 来自内核 virtio 队列 D 态线程，非计算负载）。

## 采集方法

- 入口：逐候选 `python3 tools/performance.py baseline --id <id> --samples auto --cpu 2`；每候选独立进程，板内串行。
- 分片：按 aarch64 已发布基线的 auto 采样耗时估算均衡分为 58（212）/60（213）候选；sign-32 按政策整体跳过。
- `auto` 采样：每参数至少 3、至多 30 样本，采样阶段墙钟预算 15 s（单次慢操作可超预算）；暖机与逐样本正确性比较在计时外。签名/哈希消息 56 字节。
- kem-20/kem-35 的 CMake 默认 selection 仅含 scalar 集成后端，参考采集改用 `--modules build/modules`（模块包 selection 含 reference），其余候选走默认路径。
- 合并：`tools/merge_k3_baselines.py` 以 aarch64 发布数据的 589 profile 清单为规范索引，跨板重组；覆盖校验 119 候选 / 589 profile / 580 pass / 0 缺口。
- 成功样本合计 13,549；操作统计 1,707 行。

## 排除与受限

- 排除（5，样本数 0）：sign-32 UVW-128/256/512（项目范围排除）；sign-30 TRINE-512-Balanced/ShortSig（高耗时临时排除）。TRINE-128/256 正常测量。
- 官方受限（4）：sign-19 Phoenix-SM3-384f/384s/512f/512s（作者宽输出 SM3 profile 明确不可用；实验 PQForge-Wide 实例独立测量）。

## 可移植性修复（riscv64）

1. `tools/compat/riscv/{immintrin,x86intrin}.h`：参考源码中未使用的 x86 include 的 stub 声明（沿用 aarch64 compat 机制；sign-15、kem-01 等）。真实 intrinsic 仍会编译报错，须显式移植。
2. kem-12（CTL）：riscv64 gcc 无 libquadmath 且不接受 `Q` 字面量后缀。处理与 aarch64 的 `__float128→long double` 映射等价（riscv64 long double 同为 IEEE binary128）：
   - `tools/compat/riscv/quadmath.h` 提供类型/函数映射；
   - 空 stub `libquadmath.so` 满足 Makefile 的 `-lquadmath`（所有用到的 quadmath 函数均被宏映射，无真实符号引用）；
   - 因 vendor 源码受 upstream.json 哈希钉住，`Q→L` 字面量重写在隔离工作区副本上进行（`sed -E 's/([0-9.])Q\b/\1L/g'`，仅 REF 路径 3 个 ntru_solver.c），产物回填 vendor 构建目录；钉住源码未改动。
   - 证据：`receipts/kem-12.rewrite.diff`（重写差异）、`receipts/kem-12.manual-build.log`（构建日志）；`pqforge-ngcc test libCTL-257-512.so` PASS，采集逐样本正确性通过。

## 解读注意

- 重负载参数 N=3（auto 下限）：TRINE-256-Balanced K3 单次 sign ~843 s、verify ~530 s（aarch64 分别 44.8 s/29.6 s，K3 标量慢约 18 倍）；QCTM、NIIKE、Chinith、VDOO 等同理。小样本 P95 须结合 N 解读。
- 部分参数的多次测量重复固定输入案例，不等同于独立随机输入。
- 极短操作可能测得 0 ns，按实际记录保留并标记计时分辨率受限（K3 分辨率 1 ns，未观察到）。
- 两板为同型号同配置，但非同一物理板；跨板候选间对比存在个体差异，算法内 scalar/优化对照后续将在同一板同一核上配对测量。
- 构建收据（输入哈希、编译命令、host）：`receipts/k3-p21{2,3}-build.json`、模块清单 `receipts/k3-p21{2,3}-modules.json`；逐候选采集目录哈希见 `merge-report.json` 的 `collection_origins_sha256`。完整过程日志留在工作区外缓存（/tmp/k3-results）。
