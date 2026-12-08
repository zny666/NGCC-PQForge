# sign-25 SQIsign2D2：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-25` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096361562112.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：SQIsign2D2
- 测量的实现版本：参考实现
- 参数集：`SQISign2Dsquare-Level1-eff_compressed`, `SQISign2Dsquare-Level1-eff_uncompressed`, `SQISign2Dsquare-Level1-sec_compressed`, `SQISign2Dsquare-Level1-sec_uncompressed`, `SQISign2Dsquare-Level2-eff_compressed`, `SQISign2Dsquare-Level2-eff_uncompressed`, `SQISign2Dsquare-Level2-sec_compressed`, `SQISign2Dsquare-Level2-sec_uncompressed`, `SQISign2Dsquare-Level3-eff_compressed`, `SQISign2Dsquare-Level3-eff_uncompressed`, `SQISign2Dsquare-Level3-sec_compressed`, `SQISign2Dsquare-Level3-sec_uncompressed`, `SQISign2Dsquare-Level5-eff_compressed`, `SQISign2Dsquare-Level5-eff_uncompressed`, `SQISign2Dsquare-Level5-sec_compressed`, `SQISign2Dsquare-Level5-sec_uncompressed`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-25/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level1-sec_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level2-eff_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 测试框架默认配置 | 密码功能失败 [1] |
| `SQISign2Dsquare-Level2-sec_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level3-eff_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level3-sec_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level5-eff_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level5-sec_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 指南配置 | 通过 |

[1] 密码功能失败：验签结果由栈中残留内容决定，导致 sig_verify 接受被修改的消息（已确认问题 sign-25-1）。密钥生成和签名正常计时；验签耗时对应有缺陷的验证器。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成 | 48.79 M | 23.4 ms | 42.8 | 23.4 ms | 225 (5 × 45) |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名 | 162.12 M | 77.8 ms | 12.8 | 77.9 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签 | 34.65 M | 16.7 ms | 59.9 | 16.7 ms | 300 (5 × 60) |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成 | 25.31 M | 12.2 ms | 82.2 | 12.2 ms | 440 (5 × 88) |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名 | 139.10 M | 66.7 ms | 15 | 66.7 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签 | 28.48 M | 13.7 ms | 72.9 | 13.7 ms | 360 (5 × 72) |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成 | 67.27 M | 32.2 ms | 31 | 32.2 ms | 155 (5 × 31) |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名 | 223.10 M | 107 ms | 9.34 | 107 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签 | 46.29 M | 22.3 ms | 44.9 | 22.3 ms | 220 (5 × 44) |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成 | 38.91 M | 18.7 ms | 53.5 | 18.7 ms | 280 (5 × 56) |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名 | 217.06 M | 104 ms | 9.61 | 104 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签 | 45.58 M | 21.9 ms | 45.6 | 21.9 ms | 225 (5 × 45) |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成 | 53.82 M | 25.9 ms | 38.6 | 25.9 ms | 200 (5 × 40) |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名 | 177.99 M | 85.8 ms | 11.7 | 85.8 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签 | 41.99 M | 20.3 ms | 49.3 | 20.3 ms | 250 (5 × 50) |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成 | 28.88 M | 13.9 ms | 71.7 | 13.9 ms | 380 (5 × 76) |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名 | 168.46 M | 81 ms | 12.3 | 81 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签 | 38.76 M | 18.7 ms | 53.4 | 18.7 ms | 270 (5 × 54) |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成 | 122.46 M | 58.6 ms | 17.1 | 58.6 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名 | 394.31 M | 190 ms | 5.25 | 189 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签 | 98.08 M | 47.1 ms | 21.2 | 47.1 ms | 110 (5 × 22) |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成 | 60.07 M | 28.8 ms | 34.7 | 28.8 ms | 175 (5 × 35) |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名 | 330.40 M | 158 ms | 6.32 | 158 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签 | 71.94 M | 34.6 ms | 28.9 | 34.6 ms | 145 (5 × 29) |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成 | 263.66 M | 126 ms | 7.92 | 126 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名 | 899.01 M | 432 ms | 2.31 | 431 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签 | 202.48 M | 97.2 ms | 10.3 | 97.2 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成 | 141.90 M | 68 ms | 14.7 | 68 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名 | 844.61 M | 406 ms | 2.46 | 405 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签 | 189.07 M | 90.8 ms | 11 | 90.8 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成 | 371.43 M | 178 ms | 5.63 | 178 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名 | 1.19 G | 570 ms | 1.75 | 570 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签 | 264.35 M | 127 ms | 7.88 | 127 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成 | 198.03 M | 94.9 ms | 10.5 | 94.9 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名 | 1.13 G | 543 ms | 1.84 | 542 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签 | 246.60 M | 118 ms | 8.45 | 118 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成 | 1.92 G | 923 ms | 1.08 | 922 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名 | 6.25 G | 2.99 s | 0.335 | 2.99 s | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签 | 1.37 G | 658 ms | 1.52 | 656 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成 | 1.01 G | 481 ms | 2.08 | 481 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名 | 5.67 G | 2.73 s | 0.367 | 2.73 s | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签 | 1.20 G | 575 ms | 1.74 | 574 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成 | 2.50 G | 1.2 s | 0.832 | 1.2 s | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名 | 7.95 G | 3.82 s | 0.262 | 3.82 s | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签 | 1.77 G | 852 ms | 1.17 | 849 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成 | 1.32 G | 635 ms | 1.57 | 633 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名 | 7.23 G | 3.46 s | 0.289 | 3.45 s | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签 | 1.52 G | 731 ms | 1.37 | 730 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成 | 264509 | 1948 KiB | 11636 KiB |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名 | 264509 | 2664 KiB | 23760 KiB |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签 | 264509 | 3712 KiB | 24180 KiB |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成 | 262429 | 1960 KiB | 18652 KiB |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名 | 262429 | 2652 KiB | 17212 KiB |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签 | 262429 | 3400 KiB | 27736 KiB |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成 | 264033 | 1952 KiB | 10956 KiB |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名 | 264033 | 2708 KiB | 29872 KiB |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签 | 264033 | 4088 KiB | 23760 KiB |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成 | 261633 | 1944 KiB | 16152 KiB |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名 | 261633 | 2716 KiB | 21260 KiB |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签 | 261633 | 3628 KiB | 23876 KiB |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成 | 263565 | 1964 KiB | 14560 KiB |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名 | 263565 | 2776 KiB | 34216 KiB |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签 | 263565 | 4340 KiB | 30248 KiB |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成 | – | 1984 KiB | 23336 KiB |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名 | – | 2744 KiB | 24296 KiB |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签 | – | 3884 KiB | 31728 KiB |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成 | 279385 | 1956 KiB | 9824 KiB |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名 | 279385 | 2840 KiB | 41740 KiB |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签 | 279385 | 4752 KiB | 19928 KiB |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成 | 277073 | 1976 KiB | 14872 KiB |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名 | 277073 | 2824 KiB | 29372 KiB |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签 | 277073 | 4116 KiB | 23508 KiB |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成 | 307153 | 1944 KiB | 16444 KiB |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名 | 307153 | 3200 KiB | 81828 KiB |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签 | 307153 | 7048 KiB | 32860 KiB |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成 | 304817 | 2000 KiB | 15864 KiB |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名 | 304817 | 3156 KiB | 56500 KiB |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签 | 304817 | 5816 KiB | 31620 KiB |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成 | 312957 | 1988 KiB | 18448 KiB |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名 | 312957 | 3348 KiB | 91596 KiB |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签 | 312957 | 7600 KiB | 36684 KiB |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成 | 310429 | 1980 KiB | 17836 KiB |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名 | 310429 | 3304 KiB | 63068 KiB |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签 | 310429 | 6216 KiB | 35260 KiB |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成 | 438793 | 2012 KiB | 54296 KiB |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名 | 438793 | 6452 KiB | 333488 KiB |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签 | 438793 | 19576 KiB | 118292 KiB |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成 | 436457 | 2008 KiB | 53064 KiB |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名 | 436457 | 5144 KiB | 206240 KiB |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签 | 436457 | 14836 KiB | 113516 KiB |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成 | 459293 | 2004 KiB | 60204 KiB |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名 | 459293 | 5468 KiB | 336032 KiB |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签 | 459293 | 21388 KiB | 130620 KiB |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成 | 455365 | 2000 KiB | 58872 KiB |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名 | 455365 | 5412 KiB | 227888 KiB |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签 | 455365 | 16128 KiB | 125328 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 65 | 240 | 168 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 64 | 488 | 200 |
| `SQISign2Dsquare-Level1-sec_compressed` | 69 | 257 | 178 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 68 | 521 | 212 |
| `SQISign2Dsquare-Level2-eff_compressed` | 81 | 298 | 208 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 80 | 610 | 248 |
| `SQISign2Dsquare-Level2-sec_compressed` | 85 | 315 | 218 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 84 | 643 | 260 |
| `SQISign2Dsquare-Level3-eff_compressed` | 129 | 468 | 326 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 128 | 976 | 392 |
| `SQISign2Dsquare-Level3-sec_compressed` | 133 | 489 | 338 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 132 | 1009 | 404 |
| `SQISign2Dsquare-Level5-eff_compressed` | 257 | 936 | 648 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 256 | 1952 | 776 |
| `SQISign2Dsquare-Level5-sec_compressed` | 269 | 982 | 678 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 268 | 2046 | 812 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成 | 0.0% | 2.6% | drng 277 |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名 | 0.5% | 1.1% | drng 397, pseudohash 56.6 |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签 | 1.2% | 0.0% | pseudohash 32 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成 | 0.0% | 4.6% | drng 260 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名 | 0.4% | 1.6% | drng 474, pseudohash 40.5 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签 | 1.4% | 0.0% | pseudohash 32 |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成 | 0.0% | 2.0% | drng 293 |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名 | 0.0% | 1.2% | drng 588, pseudohash 2 |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成 | 0.0% | 3.1% | drng 266 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名 | 0.0% | 0.7% | drng 355, pseudohash 2.2 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成 | 0.0% | 2.5% | drng 305 |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名 | 2.6% | 0.9% | drng 362, pseudohash 363 |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签 | 15% | 0.0% | pseudohash 512 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成 | 0.0% | 4.5% | drng 286 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名 | 2.4% | 1.1% | drng 411, pseudohash 315 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签 | 17% | 0.0% | pseudohash 512 |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成 | 0.0% | 1.5% | drng 406 |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名 | 0.0% | 0.3% | drng 277, pseudohash 2 |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成 | 0.0% | 2.7% | drng 357 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名 | 0.0% | 0.3% | drng 240, pseudohash 1.71 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成 | 0.0% | 0.8% | drng 474 |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名 | 1.0% | 0.3% | drng 504, pseudohash 683 |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签 | 6.4% | 0.0% | pseudohash 1.02e+03 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成 | 0.0% | 1.6% | drng 498 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名 | 1.0% | 0.3% | drng 512, pseudohash 683 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签 | 6.9% | 0.0% | pseudohash 1.02e+03 |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成 | 0.0% | 0.6% | drng 514 |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名 | 0.0% | 0.1% | drng 193, pseudohash 1.33 |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成 | 0.0% | 1.2% | drng 517 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名 | 0.0% | 0.2% | drng 353, pseudohash 1.33 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成 | 0.0% | 0.3% | drng 1.32e+03 |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名 | 0.1% | 0.1% | drng 1.25e+03, pseudohash 171 |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签 | 0.7% | 0.0% | pseudohash 256 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成 | 0.0% | 0.6% | drng 1.32e+03 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名 | 0.1% | 0.2% | drng 2.01e+03, pseudohash 171 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签 | 0.8% | 0.0% | pseudohash 256 |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成 | 0.0% | 0.5% | drng 2.29e+03 |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名 | 0.0% | 0.1% | drng 1.25e+03, pseudohash 1 |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成 | 0.0% | 0.8% | drng 2.29e+03 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名 | 0.0% | 0.1% | drng 1.27e+03, pseudohash 1 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | KAT 日志（sha256 `b6d062497ef81cc3…`） | `kat/sign-25/SQISign2Dsquare-Level1-eff_compressed.log` |
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | KAT 日志（sha256 `e3a51a843bd63987…`） | `kat/sign-25/SQISign2Dsquare-Level1-eff_uncompressed.log` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | KAT 日志（sha256 `baaefc82aa955650…`） | `kat/sign-25/SQISign2Dsquare-Level1-sec_compressed.log` |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | KAT 日志（sha256 `caff1a94bfd3b6bc…`） | `kat/sign-25/SQISign2Dsquare-Level1-sec_uncompressed.log` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | KAT 日志（sha256 `0cb7c3cb53c75efb…`） | `kat/sign-25/SQISign2Dsquare-Level2-eff_compressed.log` |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | KAT 日志（sha256 `1d4adeb5167123af…`） | `kat/sign-25/SQISign2Dsquare-Level2-eff_uncompressed.log` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | KAT 日志（sha256 `218b8880f48076aa…`） | `kat/sign-25/SQISign2Dsquare-Level2-sec_compressed.log` |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | KAT 日志（sha256 `2e38aa4b95adbe20…`） | `kat/sign-25/SQISign2Dsquare-Level2-sec_uncompressed.log` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | KAT 日志（sha256 `945f5ef8331c5135…`） | `kat/sign-25/SQISign2Dsquare-Level3-eff_compressed.log` |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | KAT 日志（sha256 `8f6e225aa5fa2ead…`） | `kat/sign-25/SQISign2Dsquare-Level3-eff_uncompressed.log` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | KAT 日志（sha256 `f7802ec96b30b9c4…`） | `kat/sign-25/SQISign2Dsquare-Level3-sec_compressed.log` |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | KAT 日志（sha256 `6918298bac5ecb34…`） | `kat/sign-25/SQISign2Dsquare-Level3-sec_uncompressed.log` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | KAT 日志（sha256 `6acf9e24036da424…`） | `kat/sign-25/SQISign2Dsquare-Level5-eff_compressed.log` |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | KAT 日志（sha256 `3fdf74a3b0f96f56…`） | `kat/sign-25/SQISign2Dsquare-Level5-eff_uncompressed.log` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | KAT 日志（sha256 `00b8b602c6171ba5…`） | `kat/sign-25/SQISign2Dsquare-Level5-sec_compressed.log` |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | KAT 日志（sha256 `4872b0fff4a1c4bc…`） | `kat/sign-25/SQISign2Dsquare-Level5-sec_uncompressed.log` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
