# sign-21 ReSolveD-ɑ：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-21` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561087368974336.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：ReSolveD-ɑ
- 测量的实现版本：参考实现
- 参数集：`ReSolveD-alpha-160f`, `ReSolveD-alpha-160s`, `ReSolveD-alpha-256f`, `ReSolveD-alpha-256s`, `ReSolveD-alpha-384f`, `ReSolveD-alpha-384s`, `ReSolveD-alpha-512f`, `ReSolveD-alpha-512s`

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
| `ReSolveD-alpha-160f` | 密钥生成 | 11.70 M | 4.34 ms | 230 | 4.34 ms | 715 (5 × 143) |
| `ReSolveD-alpha-160f` | 签名 | 454.96 M | 169 ms | 5.92 | 168 ms | 100 (5 × 20) |
| `ReSolveD-alpha-160f` | 验签 | 429.40 M | 159 ms | 6.28 | 159 ms | 100 (5 × 20) |
| `ReSolveD-alpha-160s` | 密钥生成 | 11.75 M | 4.36 ms | 229 | 4.34 ms | 725 (5 × 145) |
| `ReSolveD-alpha-160s` | 签名 | 3.50 G | 1.3 s | 0.77 | 1.3 s | 100 (5 × 20) |
| `ReSolveD-alpha-160s` | 验签 | 3.47 G | 1.29 s | 0.778 | 1.29 s | 100 (5 × 20) |
| `ReSolveD-alpha-256f` | 密钥生成 | 27.35 M | 10.2 ms | 98.5 | 10.1 ms | 305 (5 × 61) |
| `ReSolveD-alpha-256f` | 签名 | 1.07 G | 397 ms | 2.52 | 397 ms | 100 (5 × 20) |
| `ReSolveD-alpha-256f` | 验签 | 1.02 G | 378 ms | 2.65 | 378 ms | 100 (5 × 20) |
| `ReSolveD-alpha-256s` | 密钥生成 | 27.42 M | 10.2 ms | 98.3 | 10.1 ms | 305 (5 × 61) |
| `ReSolveD-alpha-256s` | 签名 | 9.99 G | 3.71 s | 0.27 | 3.71 s | 100 (5 × 20) |
| `ReSolveD-alpha-256s` | 验签 | 9.90 G | 3.67 s | 0.272 | 3.67 s | 100 (5 × 20) |
| `ReSolveD-alpha-384f` | 密钥生成 | 68.50 M | 25.4 ms | 39.3 | 25.4 ms | 125 (5 × 25) |
| `ReSolveD-alpha-384f` | 签名 | 3.05 G | 1.13 s | 0.884 | 1.13 s | 100 (5 × 20) |
| `ReSolveD-alpha-384f` | 验签 | 2.91 G | 1.08 s | 0.928 | 1.08 s | 100 (5 × 20) |
| `ReSolveD-alpha-384s` | 密钥生成 | 68.54 M | 25.4 ms | 39.3 | 25.4 ms | 125 (5 × 25) |
| `ReSolveD-alpha-384s` | 签名 | 27.07 G | 10 s | 0.0996 | 10 s | 35 (5 × 7) |
| `ReSolveD-alpha-384s` | 验签 | 26.86 G | 9.97 s | 0.1 | 9.96 s | 35 (5 × 7) |
| `ReSolveD-alpha-512f` | 密钥生成 | 120.91 M | 44.9 ms | 22.3 | 44.9 ms | 100 (5 × 20) |
| `ReSolveD-alpha-512f` | 签名 | 721.69 M | 268 ms | 3.73 | 268 ms | 100 (5 × 20) |
| `ReSolveD-alpha-512f` | 验签 | 577.76 M | 214 ms | 4.66 | 214 ms | 100 (5 × 20) |
| `ReSolveD-alpha-512s` | 密钥生成 | 120.91 M | 44.9 ms | 22.3 | 44.9 ms | 100 (5 × 20) |
| `ReSolveD-alpha-512s` | 签名 | 3.67 G | 1.36 s | 0.733 | 1.36 s | 100 (5 × 20) |
| `ReSolveD-alpha-512s` | 验签 | 3.16 G | 1.17 s | 0.853 | 1.17 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `ReSolveD-alpha-160f` | 密钥生成 | 115832 | 1512 KiB | 1888 KiB |
| `ReSolveD-alpha-160f` | 签名 | 115832 | 3724 KiB | 4364 KiB |
| `ReSolveD-alpha-160f` | 验签 | 115832 | 2284 KiB | 2348 KiB |
| `ReSolveD-alpha-160s` | 密钥生成 | 115832 | 1512 KiB | 3916 KiB |
| `ReSolveD-alpha-160s` | 签名 | 115832 | 3644 KiB | 7092 KiB |
| `ReSolveD-alpha-160s` | 验签 | 115832 | 3644 KiB | 6916 KiB |
| `ReSolveD-alpha-256f` | 密钥生成 | 115836 | 1524 KiB | 4220 KiB |
| `ReSolveD-alpha-256f` | 签名 | 115836 | 2320 KiB | 5492 KiB |
| `ReSolveD-alpha-256f` | 验签 | 115836 | 3752 KiB | 4188 KiB |
| `ReSolveD-alpha-256s` | 密钥生成 | 115836 | 1520 KiB | 2388 KiB |
| `ReSolveD-alpha-256s` | 签名 | 115836 | 2316 KiB | 13340 KiB |
| `ReSolveD-alpha-256s` | 验签 | 115836 | 5228 KiB | 12684 KiB |
| `ReSolveD-alpha-384f` | 密钥生成 | 115872 | 1544 KiB | 5364 KiB |
| `ReSolveD-alpha-384f` | 签名 | 115872 | 3656 KiB | 7480 KiB |
| `ReSolveD-alpha-384f` | 验签 | 115872 | 3936 KiB | 7116 KiB |
| `ReSolveD-alpha-384s` | 密钥生成 | 115872 | 1536 KiB | 4480 KiB |
| `ReSolveD-alpha-384s` | 签名 | 115872 | 3312 KiB | 21944 KiB |
| `ReSolveD-alpha-384s` | 验签 | 115872 | 4460 KiB | 21472 KiB |
| `ReSolveD-alpha-512f` | 密钥生成 | 115872 | 1576 KiB | 6744 KiB |
| `ReSolveD-alpha-512f` | 签名 | 115872 | 3632 KiB | 10036 KiB |
| `ReSolveD-alpha-512f` | 验签 | 115872 | 4456 KiB | 9640 KiB |
| `ReSolveD-alpha-512s` | 密钥生成 | 115872 | 1560 KiB | 6472 KiB |
| `ReSolveD-alpha-512s` | 签名 | 115872 | 2612 KiB | 36840 KiB |
| `ReSolveD-alpha-512s` | 验签 | 115872 | 6020 KiB | 37076 KiB |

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
| `ReSolveD-alpha-160f` | 密钥生成 | 39% | 0.1% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-160f` | 签名 | 3.6% | 0.0% | drng 1, pseudoXOF 351 |
| `ReSolveD-alpha-160f` | 验签 | 2.5% | 0.0% | pseudoXOF 27 |
| `ReSolveD-alpha-160s` | 密钥生成 | 39% | 0.1% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-160s` | 签名 | 1.8% | 0.0% | drng 1, pseudoXOF 1.9e+03 |
| `ReSolveD-alpha-160s` | 验签 | 1.5% | 0.0% | pseudoXOF 20 |
| `ReSolveD-alpha-256f` | 密钥生成 | 44% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-256f` | 签名 | 3.7% | 0.0% | drng 1, pseudoXOF 346 |
| `ReSolveD-alpha-256f` | 验签 | 2.6% | 0.0% | pseudoXOF 41 |
| `ReSolveD-alpha-256s` | 密钥生成 | 44% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-256s` | 签名 | 1.8% | 0.0% | drng 1, pseudoXOF 6.65e+03 |
| `ReSolveD-alpha-256s` | 验签 | 1.5% | 0.0% | pseudoXOF 28 |
| `ReSolveD-alpha-384f` | 密钥生成 | 39% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-384f` | 签名 | 3.5% | 0.0% | drng 1, pseudoXOF 490 |
| `ReSolveD-alpha-384f` | 验签 | 2.6% | 0.0% | pseudoXOF 59 |
| `ReSolveD-alpha-384s` | 密钥生成 | 39% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-384s` | 签名 | 2.0% | 0.0% | drng 1, pseudoXOF 5.78e+03 |
| `ReSolveD-alpha-384s` | 验签 | 1.7% | 0.0% | pseudoXOF 40 |
| `ReSolveD-alpha-512f` | 密钥生成 | 76% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-512f` | 签名 | 41% | 0.0% | drng 1, pseudoXOF 310 |
| `ReSolveD-alpha-512f` | 验签 | 34% | 0.0% | pseudoXOF 78 |
| `ReSolveD-alpha-512s` | 密钥生成 | 76% | 0.0% | drng 2, pseudoXOF 1 |
| `ReSolveD-alpha-512s` | 签名 | 39% | 0.0% | drng 1, pseudoXOF 1.3e+04 |
| `ReSolveD-alpha-512s` | 验签 | 34% | 0.0% | pseudoXOF 52 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `ReSolveD-alpha-160f` | KAT 日志（sha256 `e4007e95a14a477b…`） | `kat/sign-21/ReSolveD-alpha-160f.log` |
| `ReSolveD-alpha-160f` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-160f__keygen.json` |
| `ReSolveD-alpha-160f` | 签名计时 | `records/sign-21/ReSolveD-alpha-160f__sign.json` |
| `ReSolveD-alpha-160f` | 验签计时 | `records/sign-21/ReSolveD-alpha-160f__verify.json` |
| `ReSolveD-alpha-160f` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-160f__keygen.json` |
| `ReSolveD-alpha-160f` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-160f__sign.json` |
| `ReSolveD-alpha-160f` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-160f__verify.json` |
| `ReSolveD-alpha-160s` | KAT 日志（sha256 `ca47b2f0dd02c472…`） | `kat/sign-21/ReSolveD-alpha-160s.log` |
| `ReSolveD-alpha-160s` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-160s__keygen.json` |
| `ReSolveD-alpha-160s` | 签名计时 | `records/sign-21/ReSolveD-alpha-160s__sign.json` |
| `ReSolveD-alpha-160s` | 验签计时 | `records/sign-21/ReSolveD-alpha-160s__verify.json` |
| `ReSolveD-alpha-160s` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-160s__keygen.json` |
| `ReSolveD-alpha-160s` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-160s__sign.json` |
| `ReSolveD-alpha-160s` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-160s__verify.json` |
| `ReSolveD-alpha-256f` | KAT 日志（sha256 `e34a2cf29f6508dc…`） | `kat/sign-21/ReSolveD-alpha-256f.log` |
| `ReSolveD-alpha-256f` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-256f__keygen.json` |
| `ReSolveD-alpha-256f` | 签名计时 | `records/sign-21/ReSolveD-alpha-256f__sign.json` |
| `ReSolveD-alpha-256f` | 验签计时 | `records/sign-21/ReSolveD-alpha-256f__verify.json` |
| `ReSolveD-alpha-256f` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-256f__keygen.json` |
| `ReSolveD-alpha-256f` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-256f__sign.json` |
| `ReSolveD-alpha-256f` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-256f__verify.json` |
| `ReSolveD-alpha-256s` | KAT 日志（sha256 `ad37a415040b3779…`） | `kat/sign-21/ReSolveD-alpha-256s.log` |
| `ReSolveD-alpha-256s` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-256s__keygen.json` |
| `ReSolveD-alpha-256s` | 签名计时 | `records/sign-21/ReSolveD-alpha-256s__sign.json` |
| `ReSolveD-alpha-256s` | 验签计时 | `records/sign-21/ReSolveD-alpha-256s__verify.json` |
| `ReSolveD-alpha-256s` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-256s__keygen.json` |
| `ReSolveD-alpha-256s` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-256s__sign.json` |
| `ReSolveD-alpha-256s` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-256s__verify.json` |
| `ReSolveD-alpha-384f` | KAT 日志（sha256 `b90b1fef8f7d7b33…`） | `kat/sign-21/ReSolveD-alpha-384f.log` |
| `ReSolveD-alpha-384f` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-384f__keygen.json` |
| `ReSolveD-alpha-384f` | 签名计时 | `records/sign-21/ReSolveD-alpha-384f__sign.json` |
| `ReSolveD-alpha-384f` | 验签计时 | `records/sign-21/ReSolveD-alpha-384f__verify.json` |
| `ReSolveD-alpha-384f` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-384f__keygen.json` |
| `ReSolveD-alpha-384f` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-384f__sign.json` |
| `ReSolveD-alpha-384f` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-384f__verify.json` |
| `ReSolveD-alpha-384s` | KAT 日志（sha256 `5fe40ac34987e04c…`） | `kat/sign-21/ReSolveD-alpha-384s.log` |
| `ReSolveD-alpha-384s` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-384s__keygen.json` |
| `ReSolveD-alpha-384s` | 签名计时 | `records/sign-21/ReSolveD-alpha-384s__sign.json` |
| `ReSolveD-alpha-384s` | 验签计时 | `records/sign-21/ReSolveD-alpha-384s__verify.json` |
| `ReSolveD-alpha-384s` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-384s__keygen.json` |
| `ReSolveD-alpha-384s` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-384s__sign.json` |
| `ReSolveD-alpha-384s` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-384s__verify.json` |
| `ReSolveD-alpha-512f` | KAT 日志（sha256 `2a4070d607ecf0f4…`） | `kat/sign-21/ReSolveD-alpha-512f.log` |
| `ReSolveD-alpha-512f` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-512f__keygen.json` |
| `ReSolveD-alpha-512f` | 签名计时 | `records/sign-21/ReSolveD-alpha-512f__sign.json` |
| `ReSolveD-alpha-512f` | 验签计时 | `records/sign-21/ReSolveD-alpha-512f__verify.json` |
| `ReSolveD-alpha-512f` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-512f__keygen.json` |
| `ReSolveD-alpha-512f` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-512f__sign.json` |
| `ReSolveD-alpha-512f` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-512f__verify.json` |
| `ReSolveD-alpha-512s` | KAT 日志（sha256 `1dfe514199aae577…`） | `kat/sign-21/ReSolveD-alpha-512s.log` |
| `ReSolveD-alpha-512s` | 密钥生成计时 | `records/sign-21/ReSolveD-alpha-512s__keygen.json` |
| `ReSolveD-alpha-512s` | 签名计时 | `records/sign-21/ReSolveD-alpha-512s__sign.json` |
| `ReSolveD-alpha-512s` | 验签计时 | `records/sign-21/ReSolveD-alpha-512s__verify.json` |
| `ReSolveD-alpha-512s` | 密钥生成哈希剖析 | `profile/sign-21/ReSolveD-alpha-512s__keygen.json` |
| `ReSolveD-alpha-512s` | 签名哈希剖析 | `profile/sign-21/ReSolveD-alpha-512s__sign.json` |
| `ReSolveD-alpha-512s` | 验签哈希剖析 | `profile/sign-21/ReSolveD-alpha-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
