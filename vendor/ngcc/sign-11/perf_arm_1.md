# sign-11 FlexTree：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-11` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077587857408.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：FlexTree
- 测量的实现版本：参考实现
- 参数集：`Flextree-160f`, `Flextree-160s`, `Flextree-256f`, `Flextree-256s`, `Flextree-384f`, `Flextree-384s`, `Flextree-512f`, `Flextree-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-11/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Flextree-160f` | 指南配置 | 通过 |
| `Flextree-160s` | 指南配置 | 通过 |
| `Flextree-256f` | 指南配置 | 通过 |
| `Flextree-256s` | 指南配置 | 通过 |
| `Flextree-384f` | 指南配置 | 通过 |
| `Flextree-384s` | 指南配置 | 通过 |
| `Flextree-512f` | 指南配置 | 通过 |
| `Flextree-512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Flextree-160f` | 密钥生成 | 13.81 M | 5.12 ms | 195 | 5.12 ms | 615 (5 × 123) |
| `Flextree-160f` | 签名 | 532.03 M | 197 ms | 5.07 | 197 ms | 100 (5 × 20) |
| `Flextree-160f` | 验签 | 14.81 M | 5.5 ms | 182 | 5.45 ms | 580 (5 × 116) |
| `Flextree-160s` | 密钥生成 | 565.27 M | 210 ms | 4.77 | 210 ms | 100 (5 × 20) |
| `Flextree-160s` | 签名 | 7.88 G | 2.92 s | 0.342 | 2.92 s | 100 (5 × 20) |
| `Flextree-160s` | 验签 | 20.31 M | 7.53 ms | 133 | 7.53 ms | 420 (5 × 84) |
| `Flextree-256f` | 密钥生成 | 44.08 M | 16.3 ms | 61.2 | 16.3 ms | 185 (5 × 37) |
| `Flextree-256f` | 签名 | 918.11 M | 341 ms | 2.94 | 340 ms | 100 (5 × 20) |
| `Flextree-256f` | 验签 | 24.21 M | 8.98 ms | 111 | 8.9 ms | 350 (5 × 70) |
| `Flextree-256s` | 密钥生成 | 460.08 M | 171 ms | 5.86 | 171 ms | 100 (5 × 20) |
| `Flextree-256s` | 签名 | 8.79 G | 3.26 s | 0.307 | 3.24 s | 100 (5 × 20) |
| `Flextree-256s` | 验签 | 37.08 M | 13.8 ms | 72.7 | 13.8 ms | 230 (5 × 46) |
| `Flextree-384f` | 密钥生成 | 623.94 M | 231 ms | 4.32 | 229 ms | 100 (5 × 20) |
| `Flextree-384f` | 签名 | 11.73 G | 4.35 s | 0.23 | 4.34 s | 85 (5 × 17) |
| `Flextree-384f` | 验签 | 118.76 M | 44.1 ms | 22.7 | 44 ms | 100 (5 × 20) |
| `Flextree-384s` | 密钥生成 | 3.10 G | 1.15 s | 0.87 | 1.15 s | 100 (5 × 20) |
| `Flextree-384s` | 签名 | 42.86 G | 15.9 s | 0.0629 | 15.9 s | 20 (5 × 4) |
| `Flextree-384s` | 验签 | 51.41 M | 19.1 ms | 52.4 | 18.9 ms | 160 (5 × 32) |
| `Flextree-512f` | 密钥生成 | 1.67 G | 619 ms | 1.62 | 619 ms | 100 (5 × 20) |
| `Flextree-512f` | 签名 | 23.54 G | 8.73 s | 0.114 | 8.69 s | 40 (5 × 8) |
| `Flextree-512f` | 验签 | 152.42 M | 56.6 ms | 17.7 | 55.8 ms | 100 (5 × 20) |
| `Flextree-512s` | 密钥生成 | 6.65 G | 2.47 s | 0.406 | 2.46 s | 100 (5 × 20) |
| `Flextree-512s` | 签名 | 80.79 G | 30 s | 0.0334 | 29.7 s | 10 (5 × 2) |
| `Flextree-512s` | 验签 | 111.38 M | 41.3 ms | 24.2 | 41.3 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Flextree-160f` | 密钥生成 | 3180096 | 1476 KiB | 1572 KiB |
| `Flextree-160f` | 签名 | 3180096 | 1508 KiB | 4764 KiB |
| `Flextree-160f` | 验签 | 3180096 | 4696 KiB | 4764 KiB |
| `Flextree-160s` | 密钥生成 | 1821632 | 1468 KiB | 1584 KiB |
| `Flextree-160s` | 签名 | 1821632 | 1520 KiB | 6608 KiB |
| `Flextree-160s` | 验签 | 1821632 | 4836 KiB | 4900 KiB |
| `Flextree-256f` | 密钥生成 | 3120784 | 1500 KiB | 1612 KiB |
| `Flextree-256f` | 签名 | 3120784 | 1548 KiB | 6836 KiB |
| `Flextree-256f` | 验签 | 3120784 | 5544 KiB | 5612 KiB |
| `Flextree-256s` | 密钥生成 | 14745816 | 1484 KiB | 1616 KiB |
| `Flextree-256s` | 签名 | 14745816 | 1548 KiB | 19660 KiB |
| `Flextree-256s` | 验签 | 14745816 | 9536 KiB | 14480 KiB |
| `Flextree-384f` | 密钥生成 | 5291912 | 1528 KiB | 1652 KiB |
| `Flextree-384f` | 签名 | 5291912 | 1584 KiB | 15332 KiB |
| `Flextree-384f` | 验签 | 5291912 | 6648 KiB | 13252 KiB |
| `Flextree-384s` | 密钥生成 | 4420016 | 1516 KiB | 1624 KiB |
| `Flextree-384s` | 签名 | 4420016 | 3596 KiB | 31304 KiB |
| `Flextree-384s` | 验签 | 4420016 | 5780 KiB | 29132 KiB |
| `Flextree-512f` | 密钥生成 | 8126040 | 3512 KiB | 3656 KiB |
| `Flextree-512f` | 签名 | 8126040 | 1656 KiB | 32984 KiB |
| `Flextree-512f` | 验签 | 8126040 | 9468 KiB | 32080 KiB |
| `Flextree-512s` | 密钥生成 | 7443216 | 1552 KiB | 1676 KiB |
| `Flextree-512s` | 签名 | 7443216 | 1608 KiB | 62444 KiB |
| `Flextree-512s` | 验签 | 7443216 | 10692 KiB | 64224 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Flextree-160f` | 40 | 80 | 18672 |
| `Flextree-160s` | 40 | 80 | 9580 |
| `Flextree-256f` | 64 | 128 | 46856 |
| `Flextree-256s` | 64 | 128 | 25420 |
| `Flextree-384f` | 96 | 192 | 73396 |
| `Flextree-384s` | 96 | 192 | 60180 |
| `Flextree-512f` | 128 | 256 | 117296 |
| `Flextree-512s` | 128 | 256 | 94948 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Flextree-160f` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 5.07e+03 |
| `Flextree-160f` | 签名 | 91% | 0.0% | drng 1, pseudoXOF 1.52e+03, sm3hash 1.84e+05 |
| `Flextree-160f` | 验签 | 97% | 0.0% | pseudoXOF 2, sm3hash 5.34e+03 |
| `Flextree-160s` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 2.09e+05 |
| `Flextree-160s` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 2.33, sm3hash 2.94e+06 |
| `Flextree-160s` | 验签 | 97% | 0.0% | pseudoXOF 2, sm3hash 7.49e+03 |
| `Flextree-256f` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 1.63e+04 |
| `Flextree-256f` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 15.5, sm3hash 3.31e+05 |
| `Flextree-256f` | 验签 | 97% | 0.0% | pseudoXOF 2, sm3hash 8.53e+03 |
| `Flextree-256s` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 1.72e+05 |
| `Flextree-256s` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 2, sm3hash 3.21e+06 |
| `Flextree-256s` | 验签 | 97% | 0.0% | pseudoXOF 2, sm3hash 1.36e+04 |
| `Flextree-384f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 7.74e+04 |
| `Flextree-384f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 1.47e+06 |
| `Flextree-384f` | 验签 | 99% | 0.0% | pseudoXOF 1.47e+04 |
| `Flextree-384s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 3.86e+05 |
| `Flextree-384s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 5.34e+06 |
| `Flextree-384s` | 验签 | 98% | 0.0% | pseudoXOF 6.18e+03 |
| `Flextree-512f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 2.08e+05 |
| `Flextree-512f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 2.85e+06 |
| `Flextree-512f` | 验签 | 98% | 0.0% | pseudoXOF 1.81e+04 |
| `Flextree-512s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 8.28e+05 |
| `Flextree-512s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 9.81e+06 |
| `Flextree-512s` | 验签 | 97% | 0.0% | pseudoXOF 1.33e+04 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Flextree-160f` | KAT 日志（sha256 `b4cfaeeec6af47f8…`） | `kat/sign-11/Flextree-160f.log` |
| `Flextree-160f` | 密钥生成计时 | `records/sign-11/Flextree-160f__keygen.json` |
| `Flextree-160f` | 签名计时 | `records/sign-11/Flextree-160f__sign.json` |
| `Flextree-160f` | 验签计时 | `records/sign-11/Flextree-160f__verify.json` |
| `Flextree-160f` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-160f__keygen.json` |
| `Flextree-160f` | 签名哈希剖析 | `profile/sign-11/Flextree-160f__sign.json` |
| `Flextree-160f` | 验签哈希剖析 | `profile/sign-11/Flextree-160f__verify.json` |
| `Flextree-160s` | KAT 日志（sha256 `3ed46dcc8f6c3c5a…`） | `kat/sign-11/Flextree-160s.log` |
| `Flextree-160s` | 密钥生成计时 | `records/sign-11/Flextree-160s__keygen.json` |
| `Flextree-160s` | 签名计时 | `records/sign-11/Flextree-160s__sign.json` |
| `Flextree-160s` | 验签计时 | `records/sign-11/Flextree-160s__verify.json` |
| `Flextree-160s` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-160s__keygen.json` |
| `Flextree-160s` | 签名哈希剖析 | `profile/sign-11/Flextree-160s__sign.json` |
| `Flextree-160s` | 验签哈希剖析 | `profile/sign-11/Flextree-160s__verify.json` |
| `Flextree-256f` | KAT 日志（sha256 `bd6ed98d67e30c6a…`） | `kat/sign-11/Flextree-256f.log` |
| `Flextree-256f` | 密钥生成计时 | `records/sign-11/Flextree-256f__keygen.json` |
| `Flextree-256f` | 签名计时 | `records/sign-11/Flextree-256f__sign.json` |
| `Flextree-256f` | 验签计时 | `records/sign-11/Flextree-256f__verify.json` |
| `Flextree-256f` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-256f__keygen.json` |
| `Flextree-256f` | 签名哈希剖析 | `profile/sign-11/Flextree-256f__sign.json` |
| `Flextree-256f` | 验签哈希剖析 | `profile/sign-11/Flextree-256f__verify.json` |
| `Flextree-256s` | KAT 日志（sha256 `1778240adcb6db56…`） | `kat/sign-11/Flextree-256s.log` |
| `Flextree-256s` | 密钥生成计时 | `records/sign-11/Flextree-256s__keygen.json` |
| `Flextree-256s` | 签名计时 | `records/sign-11/Flextree-256s__sign.json` |
| `Flextree-256s` | 验签计时 | `records/sign-11/Flextree-256s__verify.json` |
| `Flextree-256s` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-256s__keygen.json` |
| `Flextree-256s` | 签名哈希剖析 | `profile/sign-11/Flextree-256s__sign.json` |
| `Flextree-256s` | 验签哈希剖析 | `profile/sign-11/Flextree-256s__verify.json` |
| `Flextree-384f` | KAT 日志（sha256 `9c994b6646786a07…`） | `kat/sign-11/Flextree-384f.log` |
| `Flextree-384f` | 密钥生成计时 | `records/sign-11/Flextree-384f__keygen.json` |
| `Flextree-384f` | 签名计时 | `records/sign-11/Flextree-384f__sign.json` |
| `Flextree-384f` | 验签计时 | `records/sign-11/Flextree-384f__verify.json` |
| `Flextree-384f` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-384f__keygen.json` |
| `Flextree-384f` | 签名哈希剖析 | `profile/sign-11/Flextree-384f__sign.json` |
| `Flextree-384f` | 验签哈希剖析 | `profile/sign-11/Flextree-384f__verify.json` |
| `Flextree-384s` | KAT 日志（sha256 `7956cd9032b7ad59…`） | `kat/sign-11/Flextree-384s.log` |
| `Flextree-384s` | 密钥生成计时 | `records/sign-11/Flextree-384s__keygen.json` |
| `Flextree-384s` | 签名计时 | `records/sign-11/Flextree-384s__sign.json` |
| `Flextree-384s` | 验签计时 | `records/sign-11/Flextree-384s__verify.json` |
| `Flextree-384s` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-384s__keygen.json` |
| `Flextree-384s` | 签名哈希剖析 | `profile/sign-11/Flextree-384s__sign.json` |
| `Flextree-384s` | 验签哈希剖析 | `profile/sign-11/Flextree-384s__verify.json` |
| `Flextree-512f` | KAT 日志（sha256 `47b8bb871fdefe6b…`） | `kat/sign-11/Flextree-512f.log` |
| `Flextree-512f` | 密钥生成计时 | `records/sign-11/Flextree-512f__keygen.json` |
| `Flextree-512f` | 签名计时 | `records/sign-11/Flextree-512f__sign.json` |
| `Flextree-512f` | 验签计时 | `records/sign-11/Flextree-512f__verify.json` |
| `Flextree-512f` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-512f__keygen.json` |
| `Flextree-512f` | 签名哈希剖析 | `profile/sign-11/Flextree-512f__sign.json` |
| `Flextree-512f` | 验签哈希剖析 | `profile/sign-11/Flextree-512f__verify.json` |
| `Flextree-512s` | KAT 日志（sha256 `d0015a195318a7b7…`） | `kat/sign-11/Flextree-512s.log` |
| `Flextree-512s` | 密钥生成计时 | `records/sign-11/Flextree-512s__keygen.json` |
| `Flextree-512s` | 签名计时 | `records/sign-11/Flextree-512s__sign.json` |
| `Flextree-512s` | 验签计时 | `records/sign-11/Flextree-512s__verify.json` |
| `Flextree-512s` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-512s__keygen.json` |
| `Flextree-512s` | 签名哈希剖析 | `profile/sign-11/Flextree-512s__sign.json` |
| `Flextree-512s` | 验签哈希剖析 | `profile/sign-11/Flextree-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
