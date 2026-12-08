# sign-04 CEDRUSɑ：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-04` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076644139008.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：CEDRUSɑ
- 测量的实现版本：参考实现
- 参数集：`CEDRUSALPHA-160f`, `CEDRUSALPHA-160s`, `CEDRUSALPHA-256f`, `CEDRUSALPHA-256s`, `CEDRUSALPHA-384f`, `CEDRUSALPHA-384s`, `CEDRUSALPHA-512f`, `CEDRUSALPHA-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-04/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `CEDRUSALPHA-160f` | 指南配置 | 通过 |
| `CEDRUSALPHA-160s` | 指南配置 | 通过 |
| `CEDRUSALPHA-256f` | 指南配置 | 通过 |
| `CEDRUSALPHA-256s` | 指南配置 | 通过 |
| `CEDRUSALPHA-384f` | 指南配置 | 通过 |
| `CEDRUSALPHA-384s` | 指南配置 | 通过 |
| `CEDRUSALPHA-512f` | 指南配置 | 通过 |
| `CEDRUSALPHA-512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `CEDRUSALPHA-160f` | 密钥生成 | 16.05 M | 7.67 ms | 130 | 7.67 ms | 625 (5 × 125) |
| `CEDRUSALPHA-160f` | 签名 | 570.59 M | 274 ms | 3.65 | 273 ms | 100 (5 × 20) |
| `CEDRUSALPHA-160f` | 验签 | 17.73 M | 8.47 ms | 118 | 8.47 ms | 590 (5 × 118) |
| `CEDRUSALPHA-160s` | 密钥生成 | 523.56 M | 251 ms | 3.98 | 250 ms | 100 (5 × 20) |
| `CEDRUSALPHA-160s` | 签名 | 7.78 G | 3.71 s | 0.269 | 3.71 s | 100 (5 × 20) |
| `CEDRUSALPHA-160s` | 验签 | 19.14 M | 9.14 ms | 109 | 9.14 ms | 540 (5 × 108) |
| `CEDRUSALPHA-256f` | 密钥生成 | 52.40 M | 25 ms | 40 | 25 ms | 175 (5 × 35) |
| `CEDRUSALPHA-256f` | 签名 | 1.35 G | 646 ms | 1.55 | 646 ms | 100 (5 × 20) |
| `CEDRUSALPHA-256f` | 验签 | 24.20 M | 11.6 ms | 86.5 | 11.6 ms | 435 (5 × 87) |
| `CEDRUSALPHA-256s` | 密钥生成 | 793.87 M | 379 ms | 2.64 | 379 ms | 100 (5 × 20) |
| `CEDRUSALPHA-256s` | 签名 | 12.06 G | 5.79 s | 0.173 | 5.79 s | 100 (5 × 20) |
| `CEDRUSALPHA-256s` | 验签 | 29.24 M | 14 ms | 71.6 | 14 ms | 360 (5 × 72) |
| `CEDRUSALPHA-384f` | 密钥生成 | 637.31 M | 307 ms | 3.26 | 305 ms | 100 (5 × 20) |
| `CEDRUSALPHA-384f` | 签名 | 12.46 G | 5.97 s | 0.168 | 5.97 s | 100 (5 × 20) |
| `CEDRUSALPHA-384f` | 验签 | 123.74 M | 59.1 ms | 16.9 | 59 ms | 100 (5 × 20) |
| `CEDRUSALPHA-384s` | 密钥生成 | 4.10 G | 1.96 s | 0.51 | 1.96 s | 100 (5 × 20) |
| `CEDRUSALPHA-384s` | 签名 | 44.24 G | 21.2 s | 0.0471 | 21.2 s | 40 (5 × 8) |
| `CEDRUSALPHA-384s` | 验签 | 68.37 M | 32.7 ms | 30.6 | 32.6 ms | 155 (5 × 31) |
| `CEDRUSALPHA-512f` | 密钥生成 | 1.60 G | 766 ms | 1.31 | 764 ms | 100 (5 × 20) |
| `CEDRUSALPHA-512f` | 签名 | 21.00 G | 10 s | 0.0997 | 10 s | 85 (5 × 17) |
| `CEDRUSALPHA-512f` | 验签 | 145.58 M | 69.5 ms | 14.4 | 69.5 ms | 100 (5 × 20) |
| `CEDRUSALPHA-512s` | 密钥生成 | 7.68 G | 3.67 s | 0.273 | 3.67 s | 100 (5 × 20) |
| `CEDRUSALPHA-512s` | 签名 | 88.57 G | 42.3 s | 0.0236 | 42.3 s | 20 (5 × 4) |
| `CEDRUSALPHA-512s` | 验签 | 128.14 M | 61.2 ms | 16.3 | 61.2 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CEDRUSALPHA-160f` | 密钥生成 | 250461 | 1728 KiB | 2028 KiB |
| `CEDRUSALPHA-160f` | 签名 | 250461 | 1940 KiB | 2016 KiB |
| `CEDRUSALPHA-160f` | 验签 | 250461 | 1932 KiB | 1996 KiB |
| `CEDRUSALPHA-160s` | 密钥生成 | 379333 | 1696 KiB | 2092 KiB |
| `CEDRUSALPHA-160s` | 签名 | 379333 | 2044 KiB | 2144 KiB |
| `CEDRUSALPHA-160s` | 验签 | 379333 | 2052 KiB | 2120 KiB |
| `CEDRUSALPHA-256f` | 密钥生成 | 1126817 | 1756 KiB | 2884 KiB |
| `CEDRUSALPHA-256f` | 签名 | 1126817 | 2812 KiB | 2876 KiB |
| `CEDRUSALPHA-256f` | 验签 | 1126817 | 2800 KiB | 2896 KiB |
| `CEDRUSALPHA-256s` | 密钥生成 | 1691081 | 1712 KiB | 3412 KiB |
| `CEDRUSALPHA-256s` | 签名 | 1691081 | 3284 KiB | 3416 KiB |
| `CEDRUSALPHA-256s` | 验签 | 1691081 | 3332 KiB | 3420 KiB |
| `CEDRUSALPHA-384f` | 密钥生成 | 4504613 | 1788 KiB | 6188 KiB |
| `CEDRUSALPHA-384f` | 签名 | 4504613 | 6088 KiB | 6200 KiB |
| `CEDRUSALPHA-384f` | 验签 | 4504613 | 6092 KiB | 6160 KiB |
| `CEDRUSALPHA-384s` | 密钥生成 | 3942709 | 1768 KiB | 5632 KiB |
| `CEDRUSALPHA-384s` | 签名 | 3942709 | 5552 KiB | 5640 KiB |
| `CEDRUSALPHA-384s` | 验签 | 3942709 | 5564 KiB | 5656 KiB |
| `CEDRUSALPHA-512f` | 密钥生成 | 10104321 | 1684 KiB | 11580 KiB |
| `CEDRUSALPHA-512f` | 签名 | 10104321 | 11480 KiB | 11704 KiB |
| `CEDRUSALPHA-512f` | 验签 | 10104321 | 11552 KiB | 11684 KiB |
| `CEDRUSALPHA-512s` | 密钥生成 | 11401761 | 1812 KiB | 12900 KiB |
| `CEDRUSALPHA-512s` | 签名 | 11401761 | 12828 KiB | 12896 KiB |
| `CEDRUSALPHA-512s` | 验签 | 11401761 | 12812 KiB | 12908 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `CEDRUSALPHA-160f` | 40 | 80 | 19420 |
| `CEDRUSALPHA-160s` | 40 | 80 | 10300 |
| `CEDRUSALPHA-256f` | 64 | 128 | 43296 |
| `CEDRUSALPHA-256s` | 64 | 128 | 25568 |
| `CEDRUSALPHA-384f` | 96 | 192 | 76176 |
| `CEDRUSALPHA-384s` | 96 | 192 | 60672 |
| `CEDRUSALPHA-512f` | 128 | 256 | 127488 |
| `CEDRUSALPHA-512s` | 128 | 256 | 98048 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `CEDRUSALPHA-160f` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 5.74e+03 |
| `CEDRUSALPHA-160f` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 1, sm3hash 2.05e+05 |
| `CEDRUSALPHA-160f` | 验签 | 98% | 0.0% | pseudoXOF 1, sm3hash 6.09e+03 |
| `CEDRUSALPHA-160s` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 1.85e+05 |
| `CEDRUSALPHA-160s` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 1, sm3hash 2.75e+06 |
| `CEDRUSALPHA-160s` | 验签 | 98% | 0.0% | pseudoXOF 1, sm3hash 6.65e+03 |
| `CEDRUSALPHA-256f` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 1.82e+04 |
| `CEDRUSALPHA-256f` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 1, sm3hash 4.64e+05 |
| `CEDRUSALPHA-256f` | 验签 | 97% | 0.0% | pseudoXOF 1, sm3hash 8.01e+03 |
| `CEDRUSALPHA-256s` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 2.78e+05 |
| `CEDRUSALPHA-256s` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 1, sm3hash 4.17e+06 |
| `CEDRUSALPHA-256s` | 验签 | 98% | 0.0% | pseudoXOF 1, sm3hash 9.95e+03 |
| `CEDRUSALPHA-384f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 7.63e+04 |
| `CEDRUSALPHA-384f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 1.51e+06 |
| `CEDRUSALPHA-384f` | 验签 | 99% | 0.0% | pseudoXOF 1.45e+04 |
| `CEDRUSALPHA-384s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 4.92e+05 |
| `CEDRUSALPHA-384s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 5.36e+06 |
| `CEDRUSALPHA-384s` | 验签 | 99% | 0.0% | pseudoXOF 7.96e+03 |
| `CEDRUSALPHA-512f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 1.9e+05 |
| `CEDRUSALPHA-512f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 2.5e+06 |
| `CEDRUSALPHA-512f` | 验签 | 99% | 0.0% | pseudoXOF 1.66e+04 |
| `CEDRUSALPHA-512s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 9.18e+05 |
| `CEDRUSALPHA-512s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 1.06e+07 |
| `CEDRUSALPHA-512s` | 验签 | 99% | 0.0% | pseudoXOF 1.47e+04 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CEDRUSALPHA-160f` | KAT 日志（sha256 `58bead2fc71ac9c6…`） | `kat/sign-04/CEDRUSALPHA-160f.log` |
| `CEDRUSALPHA-160f` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-160f__keygen.json` |
| `CEDRUSALPHA-160f` | 签名计时 | `records/sign-04/CEDRUSALPHA-160f__sign.json` |
| `CEDRUSALPHA-160f` | 验签计时 | `records/sign-04/CEDRUSALPHA-160f__verify.json` |
| `CEDRUSALPHA-160f` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-160f__keygen.json` |
| `CEDRUSALPHA-160f` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-160f__sign.json` |
| `CEDRUSALPHA-160f` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-160f__verify.json` |
| `CEDRUSALPHA-160s` | KAT 日志（sha256 `d0e5dc37f3043047…`） | `kat/sign-04/CEDRUSALPHA-160s.log` |
| `CEDRUSALPHA-160s` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-160s__keygen.json` |
| `CEDRUSALPHA-160s` | 签名计时 | `records/sign-04/CEDRUSALPHA-160s__sign.json` |
| `CEDRUSALPHA-160s` | 验签计时 | `records/sign-04/CEDRUSALPHA-160s__verify.json` |
| `CEDRUSALPHA-160s` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-160s__keygen.json` |
| `CEDRUSALPHA-160s` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-160s__sign.json` |
| `CEDRUSALPHA-160s` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-160s__verify.json` |
| `CEDRUSALPHA-256f` | KAT 日志（sha256 `e245e4d5e4fae4b5…`） | `kat/sign-04/CEDRUSALPHA-256f.log` |
| `CEDRUSALPHA-256f` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-256f__keygen.json` |
| `CEDRUSALPHA-256f` | 签名计时 | `records/sign-04/CEDRUSALPHA-256f__sign.json` |
| `CEDRUSALPHA-256f` | 验签计时 | `records/sign-04/CEDRUSALPHA-256f__verify.json` |
| `CEDRUSALPHA-256f` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-256f__keygen.json` |
| `CEDRUSALPHA-256f` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-256f__sign.json` |
| `CEDRUSALPHA-256f` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-256f__verify.json` |
| `CEDRUSALPHA-256s` | KAT 日志（sha256 `f37910464d8fbb8c…`） | `kat/sign-04/CEDRUSALPHA-256s.log` |
| `CEDRUSALPHA-256s` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-256s__keygen.json` |
| `CEDRUSALPHA-256s` | 签名计时 | `records/sign-04/CEDRUSALPHA-256s__sign.json` |
| `CEDRUSALPHA-256s` | 验签计时 | `records/sign-04/CEDRUSALPHA-256s__verify.json` |
| `CEDRUSALPHA-256s` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-256s__keygen.json` |
| `CEDRUSALPHA-256s` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-256s__sign.json` |
| `CEDRUSALPHA-256s` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-256s__verify.json` |
| `CEDRUSALPHA-384f` | KAT 日志（sha256 `e2dd7362970666e4…`） | `kat/sign-04/CEDRUSALPHA-384f.log` |
| `CEDRUSALPHA-384f` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-384f__keygen.json` |
| `CEDRUSALPHA-384f` | 签名计时 | `records/sign-04/CEDRUSALPHA-384f__sign.json` |
| `CEDRUSALPHA-384f` | 验签计时 | `records/sign-04/CEDRUSALPHA-384f__verify.json` |
| `CEDRUSALPHA-384f` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-384f__keygen.json` |
| `CEDRUSALPHA-384f` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-384f__sign.json` |
| `CEDRUSALPHA-384f` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-384f__verify.json` |
| `CEDRUSALPHA-384s` | KAT 日志（sha256 `158bde17ef118a20…`） | `kat/sign-04/CEDRUSALPHA-384s.log` |
| `CEDRUSALPHA-384s` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-384s__keygen.json` |
| `CEDRUSALPHA-384s` | 签名计时 | `records/sign-04/CEDRUSALPHA-384s__sign.json` |
| `CEDRUSALPHA-384s` | 验签计时 | `records/sign-04/CEDRUSALPHA-384s__verify.json` |
| `CEDRUSALPHA-384s` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-384s__keygen.json` |
| `CEDRUSALPHA-384s` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-384s__sign.json` |
| `CEDRUSALPHA-384s` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-384s__verify.json` |
| `CEDRUSALPHA-512f` | KAT 日志（sha256 `829fcb77d8d4027a…`） | `kat/sign-04/CEDRUSALPHA-512f.log` |
| `CEDRUSALPHA-512f` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-512f__keygen.json` |
| `CEDRUSALPHA-512f` | 签名计时 | `records/sign-04/CEDRUSALPHA-512f__sign.json` |
| `CEDRUSALPHA-512f` | 验签计时 | `records/sign-04/CEDRUSALPHA-512f__verify.json` |
| `CEDRUSALPHA-512f` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-512f__keygen.json` |
| `CEDRUSALPHA-512f` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-512f__sign.json` |
| `CEDRUSALPHA-512f` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-512f__verify.json` |
| `CEDRUSALPHA-512s` | KAT 日志（sha256 `29624e9e32b36380…`） | `kat/sign-04/CEDRUSALPHA-512s.log` |
| `CEDRUSALPHA-512s` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-512s__keygen.json` |
| `CEDRUSALPHA-512s` | 签名计时 | `records/sign-04/CEDRUSALPHA-512s__sign.json` |
| `CEDRUSALPHA-512s` | 验签计时 | `records/sign-04/CEDRUSALPHA-512s__verify.json` |
| `CEDRUSALPHA-512s` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-512s__keygen.json` |
| `CEDRUSALPHA-512s` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-512s__sign.json` |
| `CEDRUSALPHA-512s` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
