# Lynxer（sign-14）优化证据

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Lynxer-160f | 2.99x | 9 |
| Lynxer-160s | 2.72x | 9 |
| Lynxer-256f | 4.11x | 9 |
| Lynxer-256s | 3.92x | 9 |
| Lynxer-384f | 1.46x | 9 |
| Lynxer-384s | 1.12x | 9 |
| Lynxer-512f | 5.76x | 9 |
| Lynxer-512s | 1.33x | 9 |

采纳评估中，全部八个参数相对任务起点冻结的优化版 AArch64 实现，**端到端 WALL 均值与中位数均达到 >=1.5x**；上表则相对无优化参考基线。

## 最终结果

| 参数 | WALL 均值加速比 | WALL 中位数加速比 |
| --- | ---: | ---: |
| Lynxer-160f | 14.2231x | 13.1890x |
| Lynxer-160s | 17.8768x | 17.1532x |
| Lynxer-256f | 18.7366x | 18.5586x |
| Lynxer-256s | 22.8920x | 22.4257x |
| Lynxer-384f | 6.6767x | 6.7848x |
| Lynxer-384s | 6.8649x | 7.2245x |
| Lynxer-512f | 5.7475x | 5.3617x |
| Lynxer-512s | 2.4926x | 2.5782x |

端到端按每个样本的 keygen、sign、verify 耗时之和统计。每个参数三批，每批三对，交替基线与候选执行顺序，每侧九次，消息长度 56 字节。分母始终为任务起点冻结的优化模块；结果对应下述优化组合。

## 实现方法

- **有限域：** 原 Karatsuba 与约减代码中的软件 `poly64_mul` 改为 PMULL。GF(2^64) 使用两次多项式折叠；GF(2^160) 完整乘法使用六个无进位乘积，64 位因子使用三个，覆盖已有 PMULL 的 160f。保留原域多项式、limb 顺序、顶部掩码与序列化字节。平方沿用经差分验证的乘法路径。
- **承诺与 VOLE 密码：** 160f 调用栈采样显示 PRG、承诺及重建中的软件 AES MixColumns/`bf8_mul` 为主要成本。AES-192/256 使用 AESE/AESMC 与原轮密钥；宽块 Rijndael 保留原行移位规则，使用直接 `xtime` MixColumns；SHACAL-2 使用 SHA-256 轮指令并保留无 feed-forward 的语义。原密钥展开、缓存行为及包装保持一致。
- **矩阵流：** 512f 采样主要落在矩阵 bitstream 与 SM3。原每次 256 字节 squeeze 重算全部历史输出；矩阵局部 range squeeze 仅计算所需摘要计数器，保持原输出流与矩阵采样顺序，同时加速 keygen。
- 原 SM3 汇编与共享内核保持不变。ISA 要求：`FEAT_SHA3`、`FEAT_PMULL`、`FEAT_AES`、`FEAT_SHA256`。

八个 recipe 均覆盖参数局部 `fields.c`、`enc.c`、`lynx_matrices.c`、`auxfunc.c`、`drng.c`；四个组内 helper 头文件实现优化。接入配置：[implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-14/implementation.json)。

## 验证与复现

检查整组 62 个文件均为采用源码、无废弃试验文件后冻结，通过 `TASK/task_tools.py build` 重建，再完成最终差分与测量，期间整组源码保持冻结。

各模块最终定向差分通过：1,026 组域与密码测试，覆盖乘法、平方、64 位及混合宽度因子、原地密码输出；14,168 组 XOF range/边界；12 组完整矩阵与常量。成对内置验证核对模块、参数、操作集合与公开样本校验值。验证范围限定为这些定向差分与内置检查。

平台 Apple M4 Pro、arm64、macOS；单线程串行，未硬绑核。编译包含 `-O2 -fPIC -fwrapv -fno-strict-aliasing -march=armv8.4-a+crypto+sha3`。构建、原生验证与测量统一经 `python3 tools/quiet_command.py --cores 4 --duty 1 -- CMD`。

外部证据缓存：`<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/lynxer/`。
记录：`freeze.json`、`baseline-build/sign-14.build.json`、`final-build/sign-14.build.json`、`final-build/mathdiff.json`、`final/<parameter>/receipt.json`、`parent-confirmation.json`、`STATUS.json`。

整组 SHA-256：`f1509296fc14faaf4b7b17a5c91eae0718364065bce960c779e0f7797b5ddf5d`。父确认文件绑定源码、构建、模块及原始收据哈希，并独立复算两种 WALL 加速比。任务采集器保持原样，仅将 CSV 写入句柄重定向至内存。共享/参考源码保持不变。
