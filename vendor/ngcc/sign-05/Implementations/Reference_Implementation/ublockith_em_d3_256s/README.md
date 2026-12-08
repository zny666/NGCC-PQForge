# ublockith-em-d3-256s：参考实现

[English](README-en.md)

**ublockith-em-d3-256s** 的可移植 C 参考实现。此目录有意不包含指令集加速源码、后端探测或加速构建选项。PRG 使用可移植的 Ballet-256/256 核心。

协议参数：`lambda=256`, `ell=3072`, `tau=22`, `w_grind=6`, `T_open=218`, `B=16`, `d=3`。

## 目录结构

```
.
├── KAT_SIG.c                              # KAT vector generator entry
├── Makefile                               # Portable C build rules
├── README.md                              # This document
├── auxfunc.c / auxfunc.h                  # Hash helper interface
├── bavc.c / bavc.h                        # BAVC commit/reconstruct logic
├── bench_cycles.h                         # Cycle-counter and stats helpers
├── compat.c / compat.h                    # Compatibility wrappers
├── drng.c / drng.h                        # Deterministic RNG for KAT/bench
├── endian_compat.h                        # Endian helpers/macros
├── fallbacks.h                            # Platform fallback defines
├── fields.c / fields.h                    # Portable GF arithmetic
├── macros.h                               # Shared macros
├── owf.c / owf.h                          # One-way function helpers
├── params.c / params.h                    # Parameter-set definitions
├── prg.c / prg.h                          # Portable Ballet PRG interface
├── random_oracle.c / random_oracle.h      # RO / transcript hashing helpers
├── run_kat_sig.sh                         # KAT runner script
├── sig_impl.c / sig_impl.h                # Core sign/verify implementation
├── sig_impl_internal.h                    # Internal sig implementation types
├── ublockith_em_d3_256s.c / .h            # Public API wrapper
├── ublockith_em_d3_256s_AlgorithmInstance.c / .h # Algorithm instance entry points
├── ublockith_em_d3_256s_bench.c           # Benchmark entry
├── universal_hashing.c / .h               # VOLE universal hashing
├── utils.c / utils.h                      # Common utility helpers
├── utils_ballet/                          # Portable Ballet-256/256 components
├── utils_ublock/                          # Portable uBlock components and constraints
├── vole.c / vole.h                        # VOLE protocol logic
└── output/                                # Generated KAT output
```

## 环境要求

- GCC >= 7
- GNU Make
- C11 运行时（`-lm`）

## 构建

默认构建为发布模式：

```bash
make ublockith_em_d3_256s_bench
```

`make` 和 `make REF_USE_LOOKUP_TABLES=0` 使用默认的无查表参考密码/证明辅助函数。`make REF_USE_LOOKUP_TABLES=1` 显式选择旧版查表路径。

构建设置：

| 设置 | 默认值 | 说明 |
|---------|---------|-------------|
| `NDEBUG` | `1` | `1`：发布模式（`-O3 -DNDEBUG`）；`0`：保留基础 `-O2` 选项 |
| `REF_USE_LOOKUP_TABLES` | `0` | `0`：无查表密码/证明辅助函数；`1`：旧版查表路径 |
| `USE_BALLET` / `HAVE_BALLET_CORE` | 启用 | 在 `CFLAGS` 中固定设置；构建可移植的 Ballet-256/256 PRG 核心 |

## 运行

基准测试：

```bash
./ublockith_em_d3_256s_bench
./ublockith_em_d3_256s_bench 100 0
./ublockith_em_d3_256s_bench 100 8
./ublockith_em_d3_256s_bench 100 0 --all
```

`ITERATIONS` 默认值为 `100`，表示实际执行的 KeyGen/Sign/Verify 组合次数。没有内置预热。可选的 `MESSAGE_STEP` 默认值为 `0`；消息长度为 `56 + MESSAGE_STEP*i` 字节。消息是以 `Chinith sm4th ublockith vistrutith 56-byte bench msg v1.` 开头的确定性 ASCII 字符串。

默认表为 KeyGen、Sign 和 Verify 显示 `operation`、`mean ms/op`、`mean cycles/op` 和 `mean Mcycles/op` 列，随后给出以字节计的公钥、私钥和签名尺寸。毫秒数使用 `clock()` 测量的进程用户态加系统态 CPU 时间；周期数是用户态硬件 CPU 周期，而非 TSC 计数或频率换算值。Mcycles 为周期数除以 1,000,000。无法测量周期时显示 `N/A` 及原因。

`--all` 在新进程中测量速度。在 Linux 上，随后启动另一独立新进程测量内存。速度测量使用指定的 `ITERATIONS`；内存测量包含全部三种完整 API 组合。还报告密钥/签名尺寸及在初始停止和系统调用停止点观测到的子进程最大 RSS。该数值包含初始化和全部内存测量迭代，不包含观测器。它是进程内存占用，而非各 API 的独立峰值。内存测量运行的计时被丢弃。RSS 观测需要 Linux；在 macOS 上，`--all` 完成速度测量后成功结束，RSS 显示 `N/A`。

已知答案测试（KAT）：

```bash
bash run_kat_sig.sh
```

KAT 输出写入 `output/KAT_SIG_ublockith_em_d3_256s.txt`。脚本以 `NDEBUG=1` 构建 `KAT_SIG`。要显式指定查表模式生成 KAT，请直接构建并运行目标：

```bash
make NDEBUG=1 REF_USE_LOOKUP_TABLES=1 KAT_SIG
./KAT_SIG
```

从仓库根目录运行以下命令，比较 Optimized/Reference/Test_Vectors 的哈希：

```bash
bash Chinith/Implementations/check_kat_hash.sh --variant ublockith_em_d3_256s
```
