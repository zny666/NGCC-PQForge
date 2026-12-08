# sign-03 CEDRUS+C：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-03` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076497338368.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：CEDRUS+C
- 测量的实现版本：参考实现
- 参数集：`CEDRUSC-160f`, `CEDRUSC-160s`, `CEDRUSC-256f`, `CEDRUSC-256s`, `CEDRUSC-384f`, `CEDRUSC-384s`, `CEDRUSC-512f`, `CEDRUSC-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-03/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `CEDRUSC-160f` | 指南配置 | 通过 |
| `CEDRUSC-160s` | 指南配置 | 通过 |
| `CEDRUSC-256f` | 指南配置 | 通过 |
| `CEDRUSC-256s` | 指南配置 | 通过 |
| `CEDRUSC-384f` | 指南配置 | 通过 |
| `CEDRUSC-384s` | 指南配置 | 通过 |
| `CEDRUSC-512f` | 指南配置 | 通过 |
| `CEDRUSC-512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `CEDRUSC-160f` | 密钥生成 | 14.36 M | 6.86 ms | 146 | 6.85 ms | 730 (5 × 146) |
| `CEDRUSC-160f` | 签名 | 513.49 M | 247 ms | 4.05 | 245 ms | 100 (5 × 20) |
| `CEDRUSC-160f` | 验签 | 15.34 M | 7.34 ms | 136 | 7.33 ms | 685 (5 × 137) |
| `CEDRUSC-160s` | 密钥生成 | 583.25 M | 280 ms | 3.57 | 279 ms | 100 (5 × 20) |
| `CEDRUSC-160s` | 签名 | 8.65 G | 4.15 s | 0.241 | 4.15 s | 100 (5 × 20) |
| `CEDRUSC-160s` | 验签 | 20.99 M | 10 ms | 99.8 | 9.98 ms | 495 (5 × 99) |
| `CEDRUSC-256f` | 密钥生成 | 46.43 M | 22.2 ms | 45.1 | 22.2 ms | 225 (5 × 45) |
| `CEDRUSC-256f` | 签名 | 1.24 G | 593 ms | 1.69 | 593 ms | 100 (5 × 20) |
| `CEDRUSC-256f` | 验签 | 21.30 M | 10.2 ms | 98.3 | 10.2 ms | 495 (5 × 99) |
| `CEDRUSC-256s` | 密钥生成 | 964.78 M | 464 ms | 2.16 | 461 ms | 100 (5 × 20) |
| `CEDRUSC-256s` | 签名 | 12.74 G | 6.11 s | 0.164 | 6.1 s | 100 (5 × 20) |
| `CEDRUSC-256s` | 验签 | 35.11 M | 16.8 ms | 59.6 | 16.8 ms | 300 (5 × 60) |
| `CEDRUSC-384f` | 密钥生成 | 656.21 M | 315 ms | 3.18 | 313 ms | 100 (5 × 20) |
| `CEDRUSC-384f` | 签名 | 12.48 G | 5.99 s | 0.167 | 5.99 s | 100 (5 × 20) |
| `CEDRUSC-384f` | 验签 | 125.86 M | 60.1 ms | 16.6 | 60.1 ms | 100 (5 × 20) |
| `CEDRUSC-384s` | 密钥生成 | 3.27 G | 1.57 s | 0.637 | 1.57 s | 100 (5 × 20) |
| `CEDRUSC-384s` | 签名 | 48.20 G | 23.1 s | 0.0433 | 23.1 s | 35 (5 × 7) |
| `CEDRUSC-384s` | 验签 | 53.33 M | 25.5 ms | 39.3 | 25.5 ms | 195 (5 × 39) |
| `CEDRUSC-512f` | 密钥生成 | 1.76 G | 845 ms | 1.18 | 847 ms | 100 (5 × 20) |
| `CEDRUSC-512f` | 签名 | 24.73 G | 11.9 s | 0.0843 | 11.9 s | 75 (5 × 15) |
| `CEDRUSC-512f` | 验签 | 157.20 M | 75.1 ms | 13.3 | 75.1 ms | 100 (5 × 20) |
| `CEDRUSC-512s` | 密钥生成 | 7.00 G | 3.34 s | 0.299 | 3.34 s | 100 (5 × 20) |
| `CEDRUSC-512s` | 签名 | 86.78 G | 41.4 s | 0.0241 | 41.4 s | 20 (5 × 4) |
| `CEDRUSC-512s` | 验签 | 115.31 M | 55.1 ms | 18.2 | 55.1 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CEDRUSC-160f` | 密钥生成 | 29305 | 1728 KiB | 1796 KiB |
| `CEDRUSC-160f` | 签名 | 29305 | 1708 KiB | 1820 KiB |
| `CEDRUSC-160f` | 验签 | 29305 | 1680 KiB | 1808 KiB |
| `CEDRUSC-160s` | 密钥生成 | 29201 | 1684 KiB | 1808 KiB |
| `CEDRUSC-160s` | 签名 | 29201 | 1720 KiB | 1784 KiB |
| `CEDRUSC-160s` | 验签 | 29201 | 1708 KiB | 1808 KiB |
| `CEDRUSC-256f` | 密钥生成 | 29681 | 1740 KiB | 1836 KiB |
| `CEDRUSC-256f` | 签名 | 29681 | 1728 KiB | 1840 KiB |
| `CEDRUSC-256f` | 验签 | 29681 | 1700 KiB | 1828 KiB |
| `CEDRUSC-256s` | 密钥生成 | 29609 | 1736 KiB | 1812 KiB |
| `CEDRUSC-256s` | 签名 | 29609 | 1728 KiB | 1824 KiB |
| `CEDRUSC-256s` | 验签 | 29609 | 1732 KiB | 1816 KiB |
| `CEDRUSC-384f` | 密钥生成 | 30169 | 1784 KiB | 1888 KiB |
| `CEDRUSC-384f` | 签名 | 30169 | 1788 KiB | 1856 KiB |
| `CEDRUSC-384f` | 验签 | 30169 | 1796 KiB | 1872 KiB |
| `CEDRUSC-384s` | 密钥生成 | 30385 | 1748 KiB | 1884 KiB |
| `CEDRUSC-384s` | 签名 | 30385 | 1780 KiB | 1872 KiB |
| `CEDRUSC-384s` | 验签 | 30385 | 1772 KiB | 1860 KiB |
| `CEDRUSC-512f` | 密钥生成 | 30865 | 1820 KiB | 1912 KiB |
| `CEDRUSC-512f` | 签名 | 30865 | 1844 KiB | 1928 KiB |
| `CEDRUSC-512f` | 验签 | 30865 | 1840 KiB | 1948 KiB |
| `CEDRUSC-512s` | 密钥生成 | 30729 | 1788 KiB | 1908 KiB |
| `CEDRUSC-512s` | 签名 | 30729 | 1788 KiB | 1920 KiB |
| `CEDRUSC-512s` | 验签 | 30729 | 1812 KiB | 1916 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `CEDRUSC-160f` | 40 | 80 | 19812 |
| `CEDRUSC-160s` | 40 | 80 | 9460 |
| `CEDRUSC-256f` | 64 | 128 | 43548 |
| `CEDRUSC-256s` | 64 | 128 | 24104 |
| `CEDRUSC-384f` | 96 | 192 | 75988 |
| `CEDRUSC-384s` | 96 | 192 | 61572 |
| `CEDRUSC-512f` | 128 | 256 | 121520 |
| `CEDRUSC-512s` | 128 | 256 | 98212 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `CEDRUSC-160f` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 5.01e+03 |
| `CEDRUSC-160f` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 456, sm3hash 1.79e+05 |
| `CEDRUSC-160f` | 验签 | 98% | 0.0% | pseudoXOF 1, sm3hash 5.3e+03 |
| `CEDRUSC-160s` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 2.05e+05 |
| `CEDRUSC-160s` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 3.32e+04, sm3hash 2.99e+06 |
| `CEDRUSC-160s` | 验签 | 98% | 0.0% | pseudoXOF 1, sm3hash 7.34e+03 |
| `CEDRUSC-256f` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 1.62e+04 |
| `CEDRUSC-256f` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 708, sm3hash 4.25e+05 |
| `CEDRUSC-256f` | 验签 | 98% | 0.0% | pseudoXOF 1, sm3hash 7.1e+03 |
| `CEDRUSC-256s` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 3.4e+05 |
| `CEDRUSC-256s` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 3.11e+04, sm3hash 4.34e+06 |
| `CEDRUSC-256s` | 验签 | 98% | 0.0% | pseudoXOF 1, sm3hash 1.22e+04 |
| `CEDRUSC-384f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 7.79e+04 |
| `CEDRUSC-384f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 1.48e+06 |
| `CEDRUSC-384f` | 验签 | 99% | 0.0% | pseudoXOF 1.48e+04 |
| `CEDRUSC-384s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 3.86e+05 |
| `CEDRUSC-384s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 5.46e+06 |
| `CEDRUSC-384s` | 验签 | 99% | 0.0% | pseudoXOF 6.19e+03 |
| `CEDRUSC-512f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 2.08e+05 |
| `CEDRUSC-512f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 2.88e+06 |
| `CEDRUSC-512f` | 验签 | 99% | 0.0% | pseudoXOF 1.81e+04 |
| `CEDRUSC-512s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 8.28e+05 |
| `CEDRUSC-512s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 9.97e+06 |
| `CEDRUSC-512s` | 验签 | 99% | 0.0% | pseudoXOF 1.33e+04 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CEDRUSC-160f` | KAT 日志（sha256 `ba942570c052899c…`） | `kat/sign-03/CEDRUSC-160f.log` |
| `CEDRUSC-160f` | 密钥生成计时 | `records/sign-03/CEDRUSC-160f__keygen.json` |
| `CEDRUSC-160f` | 签名计时 | `records/sign-03/CEDRUSC-160f__sign.json` |
| `CEDRUSC-160f` | 验签计时 | `records/sign-03/CEDRUSC-160f__verify.json` |
| `CEDRUSC-160f` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-160f__keygen.json` |
| `CEDRUSC-160f` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-160f__sign.json` |
| `CEDRUSC-160f` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-160f__verify.json` |
| `CEDRUSC-160s` | KAT 日志（sha256 `86580d87f29b4483…`） | `kat/sign-03/CEDRUSC-160s.log` |
| `CEDRUSC-160s` | 密钥生成计时 | `records/sign-03/CEDRUSC-160s__keygen.json` |
| `CEDRUSC-160s` | 签名计时 | `records/sign-03/CEDRUSC-160s__sign.json` |
| `CEDRUSC-160s` | 验签计时 | `records/sign-03/CEDRUSC-160s__verify.json` |
| `CEDRUSC-160s` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-160s__keygen.json` |
| `CEDRUSC-160s` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-160s__sign.json` |
| `CEDRUSC-160s` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-160s__verify.json` |
| `CEDRUSC-256f` | KAT 日志（sha256 `9edafcfc864d5524…`） | `kat/sign-03/CEDRUSC-256f.log` |
| `CEDRUSC-256f` | 密钥生成计时 | `records/sign-03/CEDRUSC-256f__keygen.json` |
| `CEDRUSC-256f` | 签名计时 | `records/sign-03/CEDRUSC-256f__sign.json` |
| `CEDRUSC-256f` | 验签计时 | `records/sign-03/CEDRUSC-256f__verify.json` |
| `CEDRUSC-256f` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-256f__keygen.json` |
| `CEDRUSC-256f` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-256f__sign.json` |
| `CEDRUSC-256f` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-256f__verify.json` |
| `CEDRUSC-256s` | KAT 日志（sha256 `3559b91fe71e81c9…`） | `kat/sign-03/CEDRUSC-256s.log` |
| `CEDRUSC-256s` | 密钥生成计时 | `records/sign-03/CEDRUSC-256s__keygen.json` |
| `CEDRUSC-256s` | 签名计时 | `records/sign-03/CEDRUSC-256s__sign.json` |
| `CEDRUSC-256s` | 验签计时 | `records/sign-03/CEDRUSC-256s__verify.json` |
| `CEDRUSC-256s` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-256s__keygen.json` |
| `CEDRUSC-256s` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-256s__sign.json` |
| `CEDRUSC-256s` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-256s__verify.json` |
| `CEDRUSC-384f` | KAT 日志（sha256 `8d39bd0b1ff6aa3a…`） | `kat/sign-03/CEDRUSC-384f.log` |
| `CEDRUSC-384f` | 密钥生成计时 | `records/sign-03/CEDRUSC-384f__keygen.json` |
| `CEDRUSC-384f` | 签名计时 | `records/sign-03/CEDRUSC-384f__sign.json` |
| `CEDRUSC-384f` | 验签计时 | `records/sign-03/CEDRUSC-384f__verify.json` |
| `CEDRUSC-384f` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-384f__keygen.json` |
| `CEDRUSC-384f` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-384f__sign.json` |
| `CEDRUSC-384f` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-384f__verify.json` |
| `CEDRUSC-384s` | KAT 日志（sha256 `41c2d712f187c7ab…`） | `kat/sign-03/CEDRUSC-384s.log` |
| `CEDRUSC-384s` | 密钥生成计时 | `records/sign-03/CEDRUSC-384s__keygen.json` |
| `CEDRUSC-384s` | 签名计时 | `records/sign-03/CEDRUSC-384s__sign.json` |
| `CEDRUSC-384s` | 验签计时 | `records/sign-03/CEDRUSC-384s__verify.json` |
| `CEDRUSC-384s` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-384s__keygen.json` |
| `CEDRUSC-384s` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-384s__sign.json` |
| `CEDRUSC-384s` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-384s__verify.json` |
| `CEDRUSC-512f` | KAT 日志（sha256 `784ab77dd8c07bbe…`） | `kat/sign-03/CEDRUSC-512f.log` |
| `CEDRUSC-512f` | 密钥生成计时 | `records/sign-03/CEDRUSC-512f__keygen.json` |
| `CEDRUSC-512f` | 签名计时 | `records/sign-03/CEDRUSC-512f__sign.json` |
| `CEDRUSC-512f` | 验签计时 | `records/sign-03/CEDRUSC-512f__verify.json` |
| `CEDRUSC-512f` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-512f__keygen.json` |
| `CEDRUSC-512f` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-512f__sign.json` |
| `CEDRUSC-512f` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-512f__verify.json` |
| `CEDRUSC-512s` | KAT 日志（sha256 `17c045bb905079a5…`） | `kat/sign-03/CEDRUSC-512s.log` |
| `CEDRUSC-512s` | 密钥生成计时 | `records/sign-03/CEDRUSC-512s__keygen.json` |
| `CEDRUSC-512s` | 签名计时 | `records/sign-03/CEDRUSC-512s__sign.json` |
| `CEDRUSC-512s` | 验签计时 | `records/sign-03/CEDRUSC-512s__verify.json` |
| `CEDRUSC-512s` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-512s__keygen.json` |
| `CEDRUSC-512s` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-512s__sign.json` |
| `CEDRUSC-512s` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
