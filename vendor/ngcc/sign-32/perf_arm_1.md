# sign-32 UVW signature：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-32` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561105735831552.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：UVW signature
- 测量的实现版本：参考实现
- 参数集：`UVW-128`, `UVW-256`, `UVW-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-32/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `UVW-128` | 测试框架默认配置 | 密码功能失败 [1] |
| `UVW-256` | 测试框架默认配置 | 密码功能失败 [1] |
| `UVW-512` | 测试框架默认配置 | 密码功能失败 [1] |

[1] 密码功能失败：sig_verify 计算验签结果，却无条件返回 0，因此接受所有签名（包括修改消息后的签名；已确认问题 sign-32-1）；生成的 KAT 文本本身与提交向量一致（sign-32/Makefile）。仍进行计时：验签耗时对应完整检查，但检查结果被丢弃。UVW-512 仅密钥生成就超过 30 分钟，因此各操作的计时调用次数很少。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `UVW-128` | 密钥生成 | 61.26 G | 22.7 s | 0.044 | 22.6 s | 15 (5 × 3) |
| `UVW-128` | 签名 | 21.01 G | 7.8 s | 0.128 | 7.79 s | 65 (5 × 13) |
| `UVW-128` | 验签 | 225.85 M | 83.8 ms | 11.9 | 83.8 ms | 100 (5 × 20) |
| `UVW-256` | 密钥生成 | 837.91 G | 311 s | 0.00322 | 311 s | 1 (1 × 1) |
| `UVW-256` | 签名 | 185.89 G | 69 s | 0.0145 | 59.2 s | 3 (3 × 1) |
| `UVW-256` | 验签 | 927.11 M | 344 ms | 2.91 | 344 ms | 100 (5 × 20) |
| `UVW-512` | 密钥生成 | 10404.84 G | 3.86e+03 s | 0.000259 | 3.86e+03 s | 1 (1 × 1) |
| `UVW-512` | 签名 | 1564.34 G | 581 s | 0.00172 | 581 s | 1 (1 × 1) |
| `UVW-512` | 验签 | 4.17 G | 1.55 s | 0.646 | 1.53 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `UVW-128` | 密钥生成 | 53892 | 1452 KiB | 96404 KiB |
| `UVW-128` | 签名 | 53892 | 64644 KiB | 385704 KiB |
| `UVW-128` | 验签 | 53892 | 63844 KiB | 64868 KiB |
| `UVW-256` | 密钥生成 | 53892 | 1448 KiB | 217272 KiB |
| `UVW-256` | 签名 | 53892 | 147076 KiB | 505540 KiB |
| `UVW-256` | 验签 | 53892 | 286204 KiB | 286268 KiB |
| `UVW-512` | 密钥生成 | 49924 | 1448 KiB | 875444 KiB |
| `UVW-512` | 签名 | 49924 | 594280 KiB | 1157544 KiB |
| `UVW-512` | 验签 | 49924 | 1158216 KiB | 1158280 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `UVW-128` | 5897612 | 40 | 1244 |
| `UVW-256` | 23040012 | 40 | 2444 |
| `UVW-512` | 95160012 | 72 | 4956 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；grep 搜索到的 AES/Keccak/OpenSSL 代码在构建后的库中不可达。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `UVW-128` | 密钥生成 | 0.0% | 1.5% | drng 3.34e+04 |
| `UVW-128` | 签名 | 0.0% | 3.1% | drng 9.74e+04, pseudoXOF 1 |
| `UVW-128` | 验签 | 2.1% | 0.0% | pseudoXOF 1 |
| `UVW-256` | 密钥生成 | 0.0% | 0.6% | drng 1.09e+05 |
| `UVW-256` | 签名 | 0.0% | 3.4% | drng 1.59e+06, pseudoXOF 1 |
| `UVW-256` | 验签 | 0.6% | 0.0% | pseudoXOF 1 |
| `UVW-512` | 密钥生成 | 0.0% | 0.3% | drng 3.51e+05 |
| `UVW-512` | 签名 | 0.0% | 0.4% | drng 2.89e+05, pseudoXOF 1 |
| `UVW-512` | 验签 | 0.2% | 0.0% | pseudoXOF 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `UVW-128` | KAT 日志（sha256 `02fbc3d4b32b6a15…`） | `kat/sign-32/UVW-128.log` |
| `UVW-128` | 密钥生成计时 | `records/sign-32/UVW-128__keygen.json` |
| `UVW-128` | 签名计时 | `records/sign-32/UVW-128__sign.json` |
| `UVW-128` | 验签计时 | `records/sign-32/UVW-128__verify.json` |
| `UVW-128` | 密钥生成哈希剖析 | `profile/sign-32/UVW-128__keygen.json` |
| `UVW-128` | 签名哈希剖析 | `profile/sign-32/UVW-128__sign.json` |
| `UVW-128` | 验签哈希剖析 | `profile/sign-32/UVW-128__verify.json` |
| `UVW-256` | KAT 日志（sha256 `d34d6e65965da1aa…`） | `kat/sign-32/UVW-256.log` |
| `UVW-256` | 密钥生成计时 | `records/sign-32/UVW-256__keygen.json` |
| `UVW-256` | 签名计时 | `records/sign-32/UVW-256__sign.json` |
| `UVW-256` | 验签计时 | `records/sign-32/UVW-256__verify.json` |
| `UVW-256` | 密钥生成哈希剖析 | `profile/sign-32/UVW-256__keygen.json` |
| `UVW-256` | 签名哈希剖析 | `profile/sign-32/UVW-256__sign.json` |
| `UVW-256` | 验签哈希剖析 | `profile/sign-32/UVW-256__verify.json` |
| `UVW-512` | KAT 日志（sha256 `af097fb460a8dd43…`） | `kat/sign-32/UVW-512.log` |
| `UVW-512` | 密钥生成计时 | `records/sign-32/UVW-512__keygen.json` |
| `UVW-512` | 签名计时 | `records/sign-32/UVW-512__sign.json` |
| `UVW-512` | 验签计时 | `records/sign-32/UVW-512__verify.json` |
| `UVW-512` | 密钥生成哈希剖析 | `profile/sign-32/UVW-512__keygen.json` |
| `UVW-512` | 签名哈希剖析 | `profile/sign-32/UVW-512__sign.json` |
| `UVW-512` | 验签哈希剖析 | `profile/sign-32/UVW-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
