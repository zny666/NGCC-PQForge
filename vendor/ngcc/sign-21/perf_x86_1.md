# sign-21 ReSolveD-ɑ：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-21` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561087368974336.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：ReSolveD-ɑ
- 测量的实现版本：参考实现
- 参数集：`ReSolveD-alpha-160f`, `ReSolveD-alpha-160s`, `ReSolveD-alpha-256f`, `ReSolveD-alpha-256s`, `ReSolveD-alpha-384f`, `ReSolveD-alpha-384s`, `ReSolveD-alpha-512f`, `ReSolveD-alpha-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-21/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `ReSolveD-alpha-160f` | 指南配置 | 通过 |
| `ReSolveD-alpha-160s` | 指南配置 | 通过 |
| `ReSolveD-alpha-256f` | 指南配置 | 通过 |
| `ReSolveD-alpha-256s` | 指南配置 | 通过 |
| `ReSolveD-alpha-384f` | 指南配置 | 通过 |
| `ReSolveD-alpha-384s` | 指南配置 | 通过 |
| `ReSolveD-alpha-512f` | 指南配置 | 通过 |
| `ReSolveD-alpha-512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `ReSolveD-alpha-160f` | 密钥生成 | 14.25 M | 6.81 ms | 147 | 6.81 ms | 720 (5 × 144) |
| `ReSolveD-alpha-160f` | 签名 | 677.96 M | 324 ms | 3.09 | 324 ms | 100 (5 × 20) |
| `ReSolveD-alpha-160f` | 验签 | 639.43 M | 305 ms | 3.27 | 305 ms | 100 (5 × 20) |
| `ReSolveD-alpha-160s` | 密钥生成 | 14.26 M | 6.82 ms | 147 | 6.82 ms | 720 (5 × 144) |
| `ReSolveD-alpha-160s` | 签名 | 4.66 G | 2.24 s | 0.447 | 2.24 s | 100 (5 × 20) |
| `ReSolveD-alpha-160s` | 验签 | 4.61 G | 2.21 s | 0.452 | 2.22 s | 100 (5 × 20) |
| `ReSolveD-alpha-256f` | 密钥生成 | 32.73 M | 15.8 ms | 63.2 | 15.8 ms | 315 (5 × 63) |
| `ReSolveD-alpha-256f` | 签名 | 1.39 G | 667 ms | 1.5 | 667 ms | 100 (5 × 20) |
| `ReSolveD-alpha-256f` | 验签 | 1.33 G | 636 ms | 1.57 | 637 ms | 100 (5 × 20) |
| `ReSolveD-alpha-256s` | 密钥生成 | 32.74 M | 15.8 ms | 63.2 | 15.8 ms | 315 (5 × 63) |
| `ReSolveD-alpha-256s` | 签名 | 13.08 G | 6.28 s | 0.159 | 6.28 s | 100 (5 × 20) |
| `ReSolveD-alpha-256s` | 验签 | 12.98 G | 6.23 s | 0.161 | 6.23 s | 100 (5 × 20) |
| `ReSolveD-alpha-384f` | 密钥生成 | 80.53 M | 38.9 ms | 25.7 | 38.9 ms | 130 (5 × 26) |
| `ReSolveD-alpha-384f` | 签名 | 3.77 G | 1.81 s | 0.552 | 1.81 s | 100 (5 × 20) |
| `ReSolveD-alpha-384f` | 验签 | 3.61 G | 1.73 s | 0.577 | 1.73 s | 100 (5 × 20) |
| `ReSolveD-alpha-384s` | 密钥生成 | 80.50 M | 38.9 ms | 25.7 | 38.9 ms | 130 (5 × 26) |
| `ReSolveD-alpha-384s` | 签名 | 33.60 G | 16.1 s | 0.0621 | 16.1 s | 55 (5 × 11) |
| `ReSolveD-alpha-384s` | 验签 | 33.31 G | 16 s | 0.0627 | 16 s | 55 (5 × 11) |
| `ReSolveD-alpha-512f` | 密钥生成 | 133.32 M | 64.4 ms | 15.5 | 64.4 ms | 100 (5 × 20) |
| `ReSolveD-alpha-512f` | 签名 | 802.75 M | 388 ms | 2.58 | 386 ms | 100 (5 × 20) |
| `ReSolveD-alpha-512f` | 验签 | 640.49 M | 308 ms | 3.25 | 307 ms | 100 (5 × 20) |
| `ReSolveD-alpha-512s` | 密钥生成 | 133.37 M | 64.4 ms | 15.5 | 64.4 ms | 100 (5 × 20) |
| `ReSolveD-alpha-512s` | 签名 | 3.82 G | 1.84 s | 0.544 | 1.84 s | 100 (5 × 20) |
| `ReSolveD-alpha-512s` | 验签 | 3.28 G | 1.58 s | 0.633 | 1.58 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `ReSolveD-alpha-160f` | 密钥生成 | 156109 | 1776 KiB | 2216 KiB |
| `ReSolveD-alpha-160f` | 签名 | 156109 | 2120 KiB | 2644 KiB |
| `ReSolveD-alpha-160f` | 验签 | 156109 | 2164 KiB | 2468 KiB |
| `ReSolveD-alpha-160s` | 密钥生成 | 156109 | 1776 KiB | 2212 KiB |
| `ReSolveD-alpha-160s` | 签名 | 156109 | 2144 KiB | 5456 KiB |
| `ReSolveD-alpha-160s` | 验签 | 156109 | 2640 KiB | 5204 KiB |
| `ReSolveD-alpha-256f` | 密钥生成 | 156133 | 1780 KiB | 2620 KiB |
| `ReSolveD-alpha-256f` | 签名 | 156133 | 1832 KiB | 3592 KiB |
| `ReSolveD-alpha-256f` | 验签 | 156133 | 2820 KiB | 3252 KiB |
| `ReSolveD-alpha-256s` | 密钥生成 | 156133 | 1776 KiB | 2660 KiB |
| `ReSolveD-alpha-256s` | 签名 | 156133 | 1848 KiB | 11816 KiB |
| `ReSolveD-alpha-256s` | 验签 | 156133 | 3612 KiB | 11276 KiB |
| `ReSolveD-alpha-384f` | 密钥生成 | 156133 | 1832 KiB | 3696 KiB |
| `ReSolveD-alpha-384f` | 签名 | 156133 | 1824 KiB | 5748 KiB |
| `ReSolveD-alpha-384f` | 验签 | 156133 | 3348 KiB | 5516 KiB |
| `ReSolveD-alpha-384s` | 密钥生成 | 156133 | 1868 KiB | 3684 KiB |
| `ReSolveD-alpha-384s` | 签名 | 156133 | 1864 KiB | 20572 KiB |
| `ReSolveD-alpha-384s` | 验签 | 156133 | 4224 KiB | 20372 KiB |
| `ReSolveD-alpha-512f` | 密钥生成 | 156149 | 1904 KiB | 5080 KiB |
| `ReSolveD-alpha-512f` | 签名 | 156149 | 1900 KiB | 8516 KiB |
| `ReSolveD-alpha-512f` | 验签 | 156149 | 4464 KiB | 8336 KiB |
| `ReSolveD-alpha-512s` | 密钥生成 | 156149 | 1824 KiB | 4992 KiB |
| `ReSolveD-alpha-512s` | 签名 | 156149 | 1868 KiB | 35288 KiB |
| `ReSolveD-alpha-512s` | 验签 | 156149 | 5812 KiB | 35072 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `ReSolveD-alpha-160f` | 121 | 40 | 6851 |
| `ReSolveD-alpha-160s` | 121 | 40 | 5307 |
| `ReSolveD-alpha-256f` | 194 | 64 | 17932 |
| `ReSolveD-alpha-256s` | 194 | 64 | 13973 |
| `ReSolveD-alpha-384f` | 288 | 96 | 40469 |
| `ReSolveD-alpha-384s` | 288 | 96 | 31575 |
| `ReSolveD-alpha-512f` | 385 | 128 | 72611 |
| `ReSolveD-alpha-512s` | 385 | 128 | 56239 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**绕过 ICCS**；采用 Keccak 预言机和 AES/Rijndael/SHACAL-2 PRG；仅定义 -DXOF_PSEUDO 时才采用 pseudoXOF（此处未定义）。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `ReSolveD-alpha-160f` | 密钥生成 | 34% | 0.1% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-160f` | 签名 | 2.5% | 0.0% | drng 1, pseudoXOF 353 |
| `ReSolveD-alpha-160f` | 验签 | 1.8% | 0.0% | pseudoXOF 27 |
| `ReSolveD-alpha-160s` | 密钥生成 | 34% | 0.1% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-160s` | 签名 | 1.4% | 0.0% | drng 1, pseudoXOF 1.9e+03 |
| `ReSolveD-alpha-160s` | 验签 | 1.2% | 0.0% | pseudoXOF 20 |
| `ReSolveD-alpha-256f` | 密钥生成 | 39% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-256f` | 签名 | 3.0% | 0.0% | drng 1, pseudoXOF 407 |
| `ReSolveD-alpha-256f` | 验签 | 2.1% | 0.0% | pseudoXOF 41 |
| `ReSolveD-alpha-256s` | 密钥生成 | 39% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-256s` | 签名 | 1.4% | 0.0% | drng 1, pseudoXOF 4.71e+03 |
| `ReSolveD-alpha-256s` | 验签 | 1.1% | 0.0% | pseudoXOF 28 |
| `ReSolveD-alpha-384f` | 密钥生成 | 36% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-384f` | 签名 | 3.0% | 0.0% | drng 1, pseudoXOF 490 |
| `ReSolveD-alpha-384f` | 验签 | 2.2% | 0.0% | pseudoXOF 59 |
| `ReSolveD-alpha-384s` | 密钥生成 | 36% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-384s` | 签名 | 1.7% | 0.0% | drng 1, pseudoXOF 5.78e+03 |
| `ReSolveD-alpha-384s` | 验签 | 1.4% | 0.0% | pseudoXOF 40 |
| `ReSolveD-alpha-512f` | 密钥生成 | 72% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-512f` | 签名 | 38% | 0.0% | drng 1, pseudoXOF 190 |
| `ReSolveD-alpha-512f` | 验签 | 33% | 0.0% | pseudoXOF 78 |
| `ReSolveD-alpha-512s` | 密钥生成 | 72% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-512s` | 签名 | 39% | 0.0% | drng 1, pseudoXOF 1.3e+04 |
| `ReSolveD-alpha-512s` | 验签 | 35% | 0.0% | pseudoXOF 52 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `ReSolveD-alpha-160f` | KAT 日志（sha256 `55b94c7c9237d7b8…`） | `kat/sign-21/ReSolveD-alpha-160f.log` |
| `ReSolveD-alpha-160f` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-160f__keygen.json` |
| `ReSolveD-alpha-160f` | 签名计时 | `records/sign-21/ReSolveD-alpha-160f__sign.json` |
| `ReSolveD-alpha-160f` | 验签计时 | `records/sign-21/ReSolveD-alpha-160f__verify.json` |
| `ReSolveD-alpha-160f` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-160f__keygen.json` |
| `ReSolveD-alpha-160f` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-160f__sign.json` |
| `ReSolveD-alpha-160f` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-160f__verify.json` |
| `ReSolveD-alpha-160s` | KAT 日志（sha256 `63629f9c598320bf…`） | `kat/sign-21/ReSolveD-alpha-160s.log` |
| `ReSolveD-alpha-160s` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-160s__keygen.json` |
| `ReSolveD-alpha-160s` | 签名计时 | `records/sign-21/ReSolveD-alpha-160s__sign.json` |
| `ReSolveD-alpha-160s` | 验签计时 | `records/sign-21/ReSolveD-alpha-160s__verify.json` |
| `ReSolveD-alpha-160s` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-160s__keygen.json` |
| `ReSolveD-alpha-160s` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-160s__sign.json` |
| `ReSolveD-alpha-160s` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-160s__verify.json` |
| `ReSolveD-alpha-256f` | KAT 日志（sha256 `879a0f292adbb08d…`） | `kat/sign-21/ReSolveD-alpha-256f.log` |
| `ReSolveD-alpha-256f` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-256f__keygen.json` |
| `ReSolveD-alpha-256f` | 签名计时 | `records/sign-21/ReSolveD-alpha-256f__sign.json` |
| `ReSolveD-alpha-256f` | 验签计时 | `records/sign-21/ReSolveD-alpha-256f__verify.json` |
| `ReSolveD-alpha-256f` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-256f__keygen.json` |
| `ReSolveD-alpha-256f` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-256f__sign.json` |
| `ReSolveD-alpha-256f` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-256f__verify.json` |
| `ReSolveD-alpha-256s` | KAT 日志（sha256 `1a46ca8bb75e7961…`） | `kat/sign-21/ReSolveD-alpha-256s.log` |
| `ReSolveD-alpha-256s` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-256s__keygen.json` |
| `ReSolveD-alpha-256s` | 签名计时 | `records/sign-21/ReSolveD-alpha-256s__sign.json` |
| `ReSolveD-alpha-256s` | 验签计时 | `records/sign-21/ReSolveD-alpha-256s__verify.json` |
| `ReSolveD-alpha-256s` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-256s__keygen.json` |
| `ReSolveD-alpha-256s` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-256s__sign.json` |
| `ReSolveD-alpha-256s` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-256s__verify.json` |
| `ReSolveD-alpha-384f` | KAT 日志（sha256 `76bd4639d02ca834…`） | `kat/sign-21/ReSolveD-alpha-384f.log` |
| `ReSolveD-alpha-384f` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-384f__keygen.json` |
| `ReSolveD-alpha-384f` | 签名计时 | `records/sign-21/ReSolveD-alpha-384f__sign.json` |
| `ReSolveD-alpha-384f` | 验签计时 | `records/sign-21/ReSolveD-alpha-384f__verify.json` |
| `ReSolveD-alpha-384f` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-384f__keygen.json` |
| `ReSolveD-alpha-384f` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-384f__sign.json` |
| `ReSolveD-alpha-384f` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-384f__verify.json` |
| `ReSolveD-alpha-384s` | KAT 日志（sha256 `478d27d642fab629…`） | `kat/sign-21/ReSolveD-alpha-384s.log` |
| `ReSolveD-alpha-384s` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-384s__keygen.json` |
| `ReSolveD-alpha-384s` | 签名计时 | `records/sign-21/ReSolveD-alpha-384s__sign.json` |
| `ReSolveD-alpha-384s` | 验签计时 | `records/sign-21/ReSolveD-alpha-384s__verify.json` |
| `ReSolveD-alpha-384s` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-384s__keygen.json` |
| `ReSolveD-alpha-384s` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-384s__sign.json` |
| `ReSolveD-alpha-384s` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-384s__verify.json` |
| `ReSolveD-alpha-512f` | KAT 日志（sha256 `985ecb3dc88da9a9…`） | `kat/sign-21/ReSolveD-alpha-512f.log` |
| `ReSolveD-alpha-512f` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-512f__keygen.json` |
| `ReSolveD-alpha-512f` | 签名计时 | `records/sign-21/ReSolveD-alpha-512f__sign.json` |
| `ReSolveD-alpha-512f` | 验签计时 | `records/sign-21/ReSolveD-alpha-512f__verify.json` |
| `ReSolveD-alpha-512f` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-512f__keygen.json` |
| `ReSolveD-alpha-512f` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-512f__sign.json` |
| `ReSolveD-alpha-512f` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-512f__verify.json` |
| `ReSolveD-alpha-512s` | KAT 日志（sha256 `cb37ed04e97a7f6b…`） | `kat/sign-21/ReSolveD-alpha-512s.log` |
| `ReSolveD-alpha-512s` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-512s__keygen.json` |
| `ReSolveD-alpha-512s` | 签名计时 | `records/sign-21/ReSolveD-alpha-512s__sign.json` |
| `ReSolveD-alpha-512s` | 验签计时 | `records/sign-21/ReSolveD-alpha-512s__verify.json` |
| `ReSolveD-alpha-512s` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-512s__keygen.json` |
| `ReSolveD-alpha-512s` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-512s__sign.json` |
| `ReSolveD-alpha-512s` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
