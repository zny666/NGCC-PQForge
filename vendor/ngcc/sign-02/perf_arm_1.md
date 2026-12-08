# sign-02 BIT: Bimodal Triangular distribution based lattice signatures：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-02` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076358926336.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：BIT: Bimodal Triangular distribution based lattice signatures
- 测量的实现版本：参考实现
- 参数集：`BiT-128`, `BiT-256`, `BiT-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-02/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `BiT-128` | 指南配置 | 通过 |
| `BiT-256` | 指南配置 | 通过 |
| `BiT-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `BiT-128` | 密钥生成 | 405.1 k | 150 µs | 6.65e+03 | 150 µs | 19210 (5 × 3842) |
| `BiT-128` | 签名 | 1.76 M | 654 µs | 1.53e+03 | 655 µs | 9335 (5 × 1867) |
| `BiT-128` | 验签 | 395.0 k | 147 µs | 6.82e+03 | 147 µs | 21010 (5 × 4202) |
| `BiT-256` | 密钥生成 | 1.12 M | 415 µs | 2.41e+03 | 415 µs | 7135 (5 × 1427) |
| `BiT-256` | 签名 | 2.47 M | 918 µs | 1.09e+03 | 918 µs | 2615 (5 × 523) |
| `BiT-256` | 验签 | 1.15 M | 428 µs | 2.33e+03 | 428 µs | 6825 (5 × 1365) |
| `BiT-512` | 密钥生成 | 3.34 M | 1.24 ms | 808 | 1.24 ms | 2480 (5 × 496) |
| `BiT-512` | 签名 | 10.51 M | 3.9 ms | 256 | 3.9 ms | 950 (5 × 190) |
| `BiT-512` | 验签 | 3.27 M | 1.21 ms | 824 | 1.21 ms | 2510 (5 × 502) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BiT-128` | 密钥生成 | 47868 | 1444 KiB | 1524 KiB |
| `BiT-128` | 签名 | 47868 | 1460 KiB | 1548 KiB |
| `BiT-128` | 验签 | 47868 | 1484 KiB | 1548 KiB |
| `BiT-256` | 密钥生成 | 49188 | 1452 KiB | 1580 KiB |
| `BiT-256` | 签名 | 49188 | 1512 KiB | 1664 KiB |
| `BiT-256` | 验签 | 49188 | 1600 KiB | 1668 KiB |
| `BiT-512` | 密钥生成 | 59588 | 1472 KiB | 1668 KiB |
| `BiT-512` | 签名 | 59588 | 1600 KiB | 1836 KiB |
| `BiT-512` | 验签 | 59588 | 1772 KiB | 1840 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `BiT-128` | 1048 | 1864 | 1504 |
| `BiT-256` | 2144 | 4160 | 3456 |
| `BiT-512` | 5056 | 9024 | 6695 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；自带的 fips202.c 已编译，但无法到达（BIT_USE_SHAKE=0）。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `BiT-128` | 密钥生成 | 78% | 2.1% | drng 2, pseudoXOF 15, sm3hash 1 |
| `BiT-128` | 签名 | 69% | 0.5% | drng 2, pseudoXOF 69.8, sm3hash 6.95 |
| `BiT-128` | 验签 | 75% | 0.0% | pseudoXOF 10, sm3hash 3 |
| `BiT-256` | 密钥生成 | 84% | 0.8% | drng 2, pseudoXOF 33, pseudohash 1 |
| `BiT-256` | 签名 | 65% | 0.3% | drng 2, pseudoXOF 56.2, pseudohash 2.88 |
| `BiT-256` | 验签 | 83% | 0.0% | pseudoXOF 31, pseudohash 3 |
| `BiT-512` | 密钥生成 | 89% | 0.3% | drng 2, pseudoXOF 51, pseudohash 1 |
| `BiT-512` | 签名 | 69% | 0.1% | drng 2, pseudoXOF 96.5, pseudohash 3.91 |
| `BiT-512` | 验签 | 87% | 0.0% | pseudoXOF 53, pseudohash 3 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BiT-128` | KAT 日志（sha256 `5ee07f4d92b643c4…`） | `kat/sign-02/BiT-128.log` |
| `BiT-128` | 密钥生成计时 | `records/sign-02/BiT-128__keygen.json` |
| `BiT-128` | 签名计时 | `records/sign-02/BiT-128__sign.json` |
| `BiT-128` | 验签计时 | `records/sign-02/BiT-128__verify.json` |
| `BiT-128` | 密钥生成哈希剖析 | `profile/sign-02/BiT-128__keygen.json` |
| `BiT-128` | 签名哈希剖析 | `profile/sign-02/BiT-128__sign.json` |
| `BiT-128` | 验签哈希剖析 | `profile/sign-02/BiT-128__verify.json` |
| `BiT-256` | KAT 日志（sha256 `c2e728e482808935…`） | `kat/sign-02/BiT-256.log` |
| `BiT-256` | 密钥生成计时 | `records/sign-02/BiT-256__keygen.json` |
| `BiT-256` | 签名计时 | `records/sign-02/BiT-256__sign.json` |
| `BiT-256` | 验签计时 | `records/sign-02/BiT-256__verify.json` |
| `BiT-256` | 密钥生成哈希剖析 | `profile/sign-02/BiT-256__keygen.json` |
| `BiT-256` | 签名哈希剖析 | `profile/sign-02/BiT-256__sign.json` |
| `BiT-256` | 验签哈希剖析 | `profile/sign-02/BiT-256__verify.json` |
| `BiT-512` | KAT 日志（sha256 `49753f44e59d3073…`） | `kat/sign-02/BiT-512.log` |
| `BiT-512` | 密钥生成计时 | `records/sign-02/BiT-512__keygen.json` |
| `BiT-512` | 签名计时 | `records/sign-02/BiT-512__sign.json` |
| `BiT-512` | 验签计时 | `records/sign-02/BiT-512__verify.json` |
| `BiT-512` | 密钥生成哈希剖析 | `profile/sign-02/BiT-512__keygen.json` |
| `BiT-512` | 签名哈希剖析 | `profile/sign-02/BiT-512__sign.json` |
| `BiT-512` | 验签哈希剖析 | `profile/sign-02/BiT-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
