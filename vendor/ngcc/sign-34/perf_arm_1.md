# sign-34 YuanYang.DSA：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-34` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561114459983872.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：YuanYang.DSA
- 测量的实现版本：参考实现
- 参数集：`yuanyang-512`, `yuanyang-1024`, `yuanyang-2048`

## 2. 测评环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟 | 固定 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-34/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `yuanyang-512` | 指南配置 | 通过 |
| `yuanyang-1024` | 指南配置 | 通过 |
| `yuanyang-2048` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 13.52 M | 5.03 ms | 199 | 5.04 ms | 675 (5 × 135) |
| `yuanyang-512` | 签名 | 6.71 M | 2.49 ms | 402 | 2.48 ms | 1365 (5 × 273) |
| `yuanyang-512` | 验签 | 182.2 k | 67.6 µs | 1.48e+04 | 67.5 µs | 31435 (5 × 6287) |
| `yuanyang-1024` | 密钥生成 | 16.58 M | 6.16 ms | 162 | 6.16 ms | 400 (5 × 80) |
| `yuanyang-1024` | 签名 | 10.83 M | 4.02 ms | 249 | 4.02 ms | 650 (5 × 130) |
| `yuanyang-1024` | 验签 | 400.8 k | 149 µs | 6.72e+03 | 148 µs | 14870 (5 × 2974) |
| `yuanyang-2048` | 密钥生成 | 71.05 M | 26.7 ms | 37.5 | 26.7 ms | 100 (5 × 20) |
| `yuanyang-2048` | 签名 | 35.17 M | 13.1 ms | 76.6 | 13 ms | 305 (5 × 61) |
| `yuanyang-2048` | 验签 | 835.6 k | 310 µs | 3.23e+03 | 310 µs | 7160 (5 × 1432) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 171312 | 1696 KiB | 5044 KiB |
| `yuanyang-512` | 签名 | 171312 | 3344 KiB | 3432 KiB |
| `yuanyang-512` | 验签 | 171312 | 3364 KiB | 3428 KiB |
| `yuanyang-1024` | 密钥生成 | 226432 | 1748 KiB | 5372 KiB |
| `yuanyang-1024` | 签名 | 226432 | 4592 KiB | 4744 KiB |
| `yuanyang-1024` | 验签 | 226432 | 4720 KiB | 4784 KiB |
| `yuanyang-2048` | 密钥生成 | 348992 | 1856 KiB | 5884 KiB |
| `yuanyang-2048` | 签名 | 348992 | 3156 KiB | 5308 KiB |
| `yuanyang-2048` | 验签 | 348992 | 5468 KiB | 5532 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `yuanyang-512` | 738 | 15584 | 561 |
| `yuanyang-1024` | 1570 | 31264 | 1150 |
| `yuanyang-2048` | 3330 | 62720 | 2364 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 0.0% | 26% | drng 77.7 |
| `yuanyang-512` | 签名 | 2.4% | 47% | drng 70.1, pseudoXOF 1.48, sm3hash 1 |
| `yuanyang-512` | 验签 | 65% | 0.0% | pseudoXOF 1, sm3hash 1 |
| `yuanyang-1024` | 密钥生成 | 0.0% | 4.5% | drng 15.5 |
| `yuanyang-1024` | 签名 | 2.3% | 46% | drng 105, pseudoXOF 1.05, sm3hash 1 |
| `yuanyang-1024` | 验签 | 59% | 0.0% | pseudoXOF 1, sm3hash 1 |
| `yuanyang-2048` | 密钥生成 | 0.0% | 22% | drng 362 |
| `yuanyang-2048` | 签名 | 2.1% | 46% | drng 339, pseudoXOF 1.69, sm3hash 1 |
| `yuanyang-2048` | 验签 | 57% | 0.0% | pseudoXOF 1, sm3hash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `yuanyang-512` | KAT 日志（sha256 `7fc99852b1bd2eda…`） | `kat/sign-34/yuanyang-512.log` |
| `yuanyang-512` | 密钥生成计时 | `records/sign-34/yuanyang-512__keygen.json` |
| `yuanyang-512` | 签名计时 | `records/sign-34/yuanyang-512__sign.json` |
| `yuanyang-512` | 验签计时 | `records/sign-34/yuanyang-512__verify.json` |
| `yuanyang-512` | 密钥生成哈希剖析 | `profile/sign-34/yuanyang-512__keygen.json` |
| `yuanyang-512` | 签名哈希剖析 | `profile/sign-34/yuanyang-512__sign.json` |
| `yuanyang-512` | 验签哈希剖析 | `profile/sign-34/yuanyang-512__verify.json` |
| `yuanyang-1024` | KAT 日志（sha256 `b400f563dbfabc97…`） | `kat/sign-34/yuanyang-1024.log` |
| `yuanyang-1024` | 密钥生成计时 | `records/sign-34/yuanyang-1024__keygen.json` |
| `yuanyang-1024` | 签名计时 | `records/sign-34/yuanyang-1024__sign.json` |
| `yuanyang-1024` | 验签计时 | `records/sign-34/yuanyang-1024__verify.json` |
| `yuanyang-1024` | 密钥生成哈希剖析 | `profile/sign-34/yuanyang-1024__keygen.json` |
| `yuanyang-1024` | 签名哈希剖析 | `profile/sign-34/yuanyang-1024__sign.json` |
| `yuanyang-1024` | 验签哈希剖析 | `profile/sign-34/yuanyang-1024__verify.json` |
| `yuanyang-2048` | KAT 日志（sha256 `b6ac4d22b8622f44…`） | `kat/sign-34/yuanyang-2048.log` |
| `yuanyang-2048` | 密钥生成计时 | `records/sign-34/yuanyang-2048__keygen.json` |
| `yuanyang-2048` | 签名计时 | `records/sign-34/yuanyang-2048__sign.json` |
| `yuanyang-2048` | 验签计时 | `records/sign-34/yuanyang-2048__verify.json` |
| `yuanyang-2048` | 密钥生成哈希剖析 | `profile/sign-34/yuanyang-2048__keygen.json` |
| `yuanyang-2048` | 签名哈希剖析 | `profile/sign-34/yuanyang-2048__sign.json` |
| `yuanyang-2048` | 验签哈希剖析 | `profile/sign-34/yuanyang-2048__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
