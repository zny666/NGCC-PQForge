# sign-26 SQIsign2D-push1/2：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-26` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096483196928.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：SQIsign2D-push1/2
- 测量的实现版本：参考实现
- 参数集：`SQIsign2D-lvl1`, `SQIsign2D-lvl2`, `SQIsign2D-lvl3`, `SQIsign2D-lvl4`

## 2. 测评环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟 | 最高 2.10 GHz，调频策略为 performance，关闭睿频和 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 测量开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-26/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `SQIsign2D-lvl1` | 测试框架默认配置 | 通过 |
| `SQIsign2D-lvl2` | 测试框架默认配置 | 通过 |
| `SQIsign2D-lvl3` | 测试框架默认配置 | 不匹配 [1] |
| `SQIsign2D-lvl4` | 测试框架默认配置 | 通过 |

[1] 提交的 Test_Vectors/KAT_SIG_SQIsign2D-lvl3.txt 拼接了 level-2 和 level-3 记录（12 条记录中有 10 条使用 level-2 的 676 字节私钥长度，而非 900），因此任何 level-3 构建都无法复现；公钥一致（sign-26/pseudocode.md，差异 2）。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `SQIsign2D-lvl1` | 密钥生成 | 558.85 M | 268 ms | 3.73 | 267 ms | 100 (5 × 20) |
| `SQIsign2D-lvl1` | 签名 | 619.25 M | 299 ms | 3.35 | 296 ms | 100 (5 × 20) |
| `SQIsign2D-lvl1` | 验签 | 135.94 M | 65 ms | 15.4 | 65.1 ms | 100 (5 × 20) |
| `SQIsign2D-lvl2` | 密钥生成 | 1.85 G | 887 ms | 1.13 | 889 ms | 100 (5 × 20) |
| `SQIsign2D-lvl2` | 签名 | 3.29 G | 1.57 s | 0.637 | 1.57 s | 100 (5 × 20) |
| `SQIsign2D-lvl2` | 验签 | 438.06 M | 210 ms | 4.77 | 210 ms | 100 (5 × 20) |
| `SQIsign2D-lvl3` | 密钥生成 | 5.57 G | 2.67 s | 0.375 | 2.67 s | 100 (5 × 20) |
| `SQIsign2D-lvl3` | 签名 | 5.32 G | 2.55 s | 0.392 | 2.56 s | 100 (5 × 20) |
| `SQIsign2D-lvl3` | 验签 | 1.33 G | 640 ms | 1.56 | 643 ms | 100 (5 × 20) |
| `SQIsign2D-lvl4` | 密钥生成 | 44.58 G | 21.4 s | 0.0467 | 21.4 s | 40 (5 × 8) |
| `SQIsign2D-lvl4` | 签名 | 39.28 G | 18.9 s | 0.053 | 18.8 s | 45 (5 × 9) |
| `SQIsign2D-lvl4` | 验签 | 9.78 G | 4.69 s | 0.213 | 4.69 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `SQIsign2D-lvl1` | 密钥生成 | 64467189 | 1968 KiB | 2864 KiB |
| `SQIsign2D-lvl1` | 签名 | 64467189 | 2696 KiB | 9208 KiB |
| `SQIsign2D-lvl1` | 验签 | 64467189 | 3204 KiB | 9212 KiB |
| `SQIsign2D-lvl2` | 密钥生成 | 96558053 | 1976 KiB | 3056 KiB |
| `SQIsign2D-lvl2` | 签名 | 96558053 | 2880 KiB | 16712 KiB |
| `SQIsign2D-lvl2` | 验签 | 96558053 | 3808 KiB | 17184 KiB |
| `SQIsign2D-lvl3` | 密钥生成 | – | 2004 KiB | 3244 KiB |
| `SQIsign2D-lvl3` | 签名 | – | 3032 KiB | 28184 KiB |
| `SQIsign2D-lvl3` | 验签 | – | 4584 KiB | 29196 KiB |
| `SQIsign2D-lvl4` | 密钥生成 | 273579493 | 1988 KiB | 4180 KiB |
| `SQIsign2D-lvl4` | 签名 | 273579493 | 4000 KiB | 52152 KiB |
| `SQIsign2D-lvl4` | 验签 | 273579493 | 11944 KiB | 117208 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `SQIsign2D-lvl1` | 64 | 456 | 150 |
| `SQIsign2D-lvl2` | 96 | 676 | 218 |
| `SQIsign2D-lvl3` | 128 | 900 | 293 |
| `SQIsign2D-lvl4` | 262 | 1838 | 593 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；通过 iccs/xof_iccs.c 适配，残留的 NIST SHAKE/AES 代码未使用。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `SQIsign2D-lvl1` | 密钥生成 | 0.0% | 0.5% | drng 595 |
| `SQIsign2D-lvl1` | 签名 | 0.0% | 1.8% | drng 2.59e+03, pseudoXOF 1 |
| `SQIsign2D-lvl1` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |
| `SQIsign2D-lvl2` | 密钥生成 | 0.0% | 0.3% | drng 1.27e+03 |
| `SQIsign2D-lvl2` | 签名 | 0.0% | 0.5% | drng 6.11e+03, pseudoXOF 1.67 |
| `SQIsign2D-lvl2` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |
| `SQIsign2D-lvl3` | 密钥生成 | 0.0% | 0.2% | drng 1.54e+03 |
| `SQIsign2D-lvl3` | 签名 | 0.0% | 1.1% | drng 1.17e+04, pseudoXOF 1 |
| `SQIsign2D-lvl3` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |
| `SQIsign2D-lvl4` | 密钥生成 | 0.0% | 0.1% | drng 4.22e+03 |
| `SQIsign2D-lvl4` | 签名 | 0.0% | 0.2% | drng 9.46e+03, pseudoXOF 1 |
| `SQIsign2D-lvl4` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `SQIsign2D-lvl1` | KAT 日志（sha256 `0ec44c0ac13d36d5…`） | `kat/sign-26/SQIsign2D-lvl1.log` |
| `SQIsign2D-lvl1` | 密钥生成计时 | `records/sign-26/SQIsign2D-lvl1__keygen.json` |
| `SQIsign2D-lvl1` | 签名计时 | `records/sign-26/SQIsign2D-lvl1__sign.json` |
| `SQIsign2D-lvl1` | 验签计时 | `records/sign-26/SQIsign2D-lvl1__verify.json` |
| `SQIsign2D-lvl1` | 密钥生成哈希剖析 | `profile/sign-26/SQIsign2D-lvl1__keygen.json` |
| `SQIsign2D-lvl1` | 签名哈希剖析 | `profile/sign-26/SQIsign2D-lvl1__sign.json` |
| `SQIsign2D-lvl1` | 验签哈希剖析 | `profile/sign-26/SQIsign2D-lvl1__verify.json` |
| `SQIsign2D-lvl2` | KAT 日志（sha256 `2d9d2f78a339a238…`） | `kat/sign-26/SQIsign2D-lvl2.log` |
| `SQIsign2D-lvl2` | 密钥生成计时 | `records/sign-26/SQIsign2D-lvl2__keygen.json` |
| `SQIsign2D-lvl2` | 签名计时 | `records/sign-26/SQIsign2D-lvl2__sign.json` |
| `SQIsign2D-lvl2` | 验签计时 | `records/sign-26/SQIsign2D-lvl2__verify.json` |
| `SQIsign2D-lvl2` | 密钥生成哈希剖析 | `profile/sign-26/SQIsign2D-lvl2__keygen.json` |
| `SQIsign2D-lvl2` | 签名哈希剖析 | `profile/sign-26/SQIsign2D-lvl2__sign.json` |
| `SQIsign2D-lvl2` | 验签哈希剖析 | `profile/sign-26/SQIsign2D-lvl2__verify.json` |
| `SQIsign2D-lvl3` | KAT 日志（sha256 `2199418541c0f31c…`） | `kat/sign-26/SQIsign2D-lvl3.log` |
| `SQIsign2D-lvl3` | 密钥生成计时 | `records/sign-26/SQIsign2D-lvl3__keygen.json` |
| `SQIsign2D-lvl3` | 签名计时 | `records/sign-26/SQIsign2D-lvl3__sign.json` |
| `SQIsign2D-lvl3` | 验签计时 | `records/sign-26/SQIsign2D-lvl3__verify.json` |
| `SQIsign2D-lvl3` | 密钥生成哈希剖析 | `profile/sign-26/SQIsign2D-lvl3__keygen.json` |
| `SQIsign2D-lvl3` | 签名哈希剖析 | `profile/sign-26/SQIsign2D-lvl3__sign.json` |
| `SQIsign2D-lvl3` | 验签哈希剖析 | `profile/sign-26/SQIsign2D-lvl3__verify.json` |
| `SQIsign2D-lvl4` | KAT 日志（sha256 `1c91fcd66cb8d45b…`） | `kat/sign-26/SQIsign2D-lvl4.log` |
| `SQIsign2D-lvl4` | 密钥生成计时 | `records/sign-26/SQIsign2D-lvl4__keygen.json` |
| `SQIsign2D-lvl4` | 签名计时 | `records/sign-26/SQIsign2D-lvl4__sign.json` |
| `SQIsign2D-lvl4` | 验签计时 | `records/sign-26/SQIsign2D-lvl4__verify.json` |
| `SQIsign2D-lvl4` | 密钥生成哈希剖析 | `profile/sign-26/SQIsign2D-lvl4__keygen.json` |
| `SQIsign2D-lvl4` | 签名哈希剖析 | `profile/sign-26/SQIsign2D-lvl4__sign.json` |
| `SQIsign2D-lvl4` | 验签哈希剖析 | `profile/sign-26/SQIsign2D-lvl4__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
