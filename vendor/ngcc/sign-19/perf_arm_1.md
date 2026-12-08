# sign-19 Phoenix：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-19` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561087113121792.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Phoenix
- 测量的实现版本：参考实现
- 参数集：`Phoenix-SHAKE-128f`, `Phoenix-SHAKE-128s`, `Phoenix-SHAKE-192f`, `Phoenix-SHAKE-192s`, `Phoenix-SHAKE-256f`, `Phoenix-SHAKE-256s`, `Phoenix-SHAKE-384f`, `Phoenix-SHAKE-384s`, `Phoenix-SHAKE-512f`, `Phoenix-SHAKE-512s`, `Phoenix-SM3-128f`, `Phoenix-SM3-128s`, `Phoenix-SM3-192f`, `Phoenix-SM3-192s`, `Phoenix-SM3-256f`, `Phoenix-SM3-256s`, `Phoenix-SM3-384f`, `Phoenix-SM3-384s`, `Phoenix-SM3-512f`, `Phoenix-SM3-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-19/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Phoenix-SHAKE-128f` | 指南配置 | 通过 |
| `Phoenix-SHAKE-128s` | 指南配置 | 通过 |
| `Phoenix-SHAKE-192f` | 指南配置 | 通过 |
| `Phoenix-SHAKE-192s` | 指南配置 | 通过 |
| `Phoenix-SHAKE-256f` | 指南配置 | 通过 |
| `Phoenix-SHAKE-256s` | 指南配置 | 通过 |
| `Phoenix-SHAKE-384f` | 指南配置 | 通过 |
| `Phoenix-SHAKE-384s` | 指南配置 | 通过 |
| `Phoenix-SHAKE-512f` | 指南配置 | 通过 |
| `Phoenix-SHAKE-512s` | 指南配置 | 通过 |
| `Phoenix-SM3-128f` | 测试框架默认配置 | 不匹配 [1] |
| `Phoenix-SM3-128s` | 测试框架默认配置 | 不匹配 [1] |
| `Phoenix-SM3-192f` | 测试框架默认配置 | 不匹配 [1] |
| `Phoenix-SM3-192s` | 测试框架默认配置 | 不匹配 [1] |
| `Phoenix-SM3-256f` | 测试框架默认配置 | 不匹配 [1] |
| `Phoenix-SM3-256s` | 测试框架默认配置 | 不匹配 [1] |
| `Phoenix-SM3-384f` | 测试框架默认配置 | 不匹配 [1] |
| `Phoenix-SM3-384s` | 测试框架默认配置 | 不匹配 [1] |
| `Phoenix-SM3-512f` | 测试框架默认配置 | 不匹配 [1] |
| `Phoenix-SM3-512s` | 测试框架默认配置 | 不匹配 [1] |

[1] 在 -O0/-O2/-O3 下，提交代码自带的 sig_verify 均拒绝提交的 SM3 KAT 签名，表明向量由不同代码生成；384/512 参数集的 SM3 路径还从 32 字节哈希输出复制 48/64 字节（越界读取）。SHAKE 参数集通过。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Phoenix-SHAKE-128f` | 密钥生成 | 9.66 M | 3.58 ms | 279 | 3.58 ms | 885 (5 × 177) |
| `Phoenix-SHAKE-128f` | 签名 | 184.27 M | 68.4 ms | 14.6 | 68.1 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-128f` | 验签 | 5.11 M | 1.9 ms | 527 | 1.9 ms | 1670 (5 × 334) |
| `Phoenix-SHAKE-128s` | 密钥生成 | 311.31 M | 115 ms | 8.66 | 115 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-128s` | 签名 | 3.24 G | 1.2 s | 0.831 | 1.2 s | 100 (5 × 20) |
| `Phoenix-SHAKE-128s` | 验签 | 12.27 M | 4.55 ms | 220 | 4.56 ms | 695 (5 × 139) |
| `Phoenix-SHAKE-192f` | 密钥生成 | 14.64 M | 5.43 ms | 184 | 5.43 ms | 580 (5 × 116) |
| `Phoenix-SHAKE-192f` | 签名 | 289.94 M | 108 ms | 9.3 | 108 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-192f` | 验签 | 7.80 M | 2.89 ms | 346 | 2.89 ms | 1090 (5 × 218) |
| `Phoenix-SHAKE-192s` | 密钥生成 | 545.11 M | 202 ms | 4.95 | 202 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-192s` | 签名 | 5.59 G | 2.08 s | 0.482 | 2.08 s | 100 (5 × 20) |
| `Phoenix-SHAKE-192s` | 验签 | 19.52 M | 7.24 ms | 138 | 7.25 ms | 435 (5 × 87) |
| `Phoenix-SHAKE-256f` | 密钥生成 | 30.28 M | 11.2 ms | 89 | 11.2 ms | 285 (5 × 57) |
| `Phoenix-SHAKE-256f` | 签名 | 584.56 M | 217 ms | 4.61 | 217 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-256f` | 验签 | 15.57 M | 5.78 ms | 173 | 5.78 ms | 550 (5 × 110) |
| `Phoenix-SHAKE-256s` | 密钥生成 | 402.70 M | 149 ms | 6.69 | 148 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-256s` | 签名 | 5.23 G | 1.94 s | 0.515 | 1.94 s | 100 (5 × 20) |
| `Phoenix-SHAKE-256s` | 验签 | 34.93 M | 13 ms | 77.2 | 12.9 ms | 250 (5 × 50) |
| `Phoenix-SHAKE-384f` | 密钥生成 | 70.15 M | 26 ms | 38.4 | 26 ms | 125 (5 × 25) |
| `Phoenix-SHAKE-384f` | 签名 | 2.09 G | 775 ms | 1.29 | 775 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-384f` | 验签 | 38.37 M | 14.2 ms | 70.3 | 14.2 ms | 225 (5 × 45) |
| `Phoenix-SHAKE-384s` | 密钥生成 | 689.50 M | 256 ms | 3.91 | 256 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-384s` | 签名 | 9.47 G | 3.51 s | 0.285 | 3.51 s | 100 (5 × 20) |
| `Phoenix-SHAKE-384s` | 验签 | 60.50 M | 22.4 ms | 44.6 | 22.5 ms | 145 (5 × 29) |
| `Phoenix-SHAKE-512f` | 密钥生成 | 218.32 M | 81 ms | 12.3 | 81 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-512f` | 签名 | 5.07 G | 1.88 s | 0.532 | 1.87 s | 100 (5 × 20) |
| `Phoenix-SHAKE-512f` | 验签 | 117.11 M | 43.4 ms | 23 | 43.4 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-512s` | 密钥生成 | 2.31 G | 857 ms | 1.17 | 843 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-512s` | 签名 | 21.13 G | 7.84 s | 0.128 | 7.79 s | 45 (5 × 9) |
| `Phoenix-SHAKE-512s` | 验签 | 37.44 M | 13.9 ms | 72 | 13.8 ms | 230 (5 × 46) |
| `Phoenix-SM3-128f` | 密钥生成 | 9.87 M | 3.66 ms | 273 | 3.66 ms | 860 (5 × 172) |
| `Phoenix-SM3-128f` | 签名 | 200.57 M | 74.4 ms | 13.4 | 74.4 ms | 100 (5 × 20) |
| `Phoenix-SM3-128f` | 验签 | 5.54 M | 2.05 ms | 487 | 2.05 ms | 1535 (5 × 307) |
| `Phoenix-SM3-128s` | 密钥生成 | 316.92 M | 118 ms | 8.5 | 117 ms | 100 (5 × 20) |
| `Phoenix-SM3-128s` | 签名 | 3.58 G | 1.33 s | 0.752 | 1.32 s | 100 (5 × 20) |
| `Phoenix-SM3-128s` | 验签 | 12.97 M | 4.81 ms | 208 | 4.72 ms | 670 (5 × 134) |
| `Phoenix-SM3-192f` | 密钥生成 | 26.66 M | 9.89 ms | 101 | 9.89 ms | 320 (5 × 64) |
| `Phoenix-SM3-192f` | 签名 | 525.98 M | 195 ms | 5.13 | 195 ms | 100 (5 × 20) |
| `Phoenix-SM3-192f` | 验签 | 14.07 M | 5.22 ms | 192 | 5.22 ms | 605 (5 × 121) |
| `Phoenix-SM3-192s` | 密钥生成 | 999.40 M | 371 ms | 2.7 | 369 ms | 100 (5 × 20) |
| `Phoenix-SM3-192s` | 签名 | 10.42 G | 3.86 s | 0.259 | 3.84 s | 90 (5 × 18) |
| `Phoenix-SM3-192s` | 验签 | 35.63 M | 13.2 ms | 75.7 | 13.2 ms | 240 (5 × 48) |
| `Phoenix-SM3-256f` | 密钥生成 | 53.48 M | 19.8 ms | 50.4 | 19.8 ms | 160 (5 × 32) |
| `Phoenix-SM3-256f` | 签名 | 1.03 G | 383 ms | 2.61 | 379 ms | 100 (5 × 20) |
| `Phoenix-SM3-256f` | 验签 | 27.29 M | 10.1 ms | 98.8 | 10.1 ms | 315 (5 × 63) |
| `Phoenix-SM3-256s` | 密钥生成 | 707.90 M | 263 ms | 3.81 | 262 ms | 100 (5 × 20) |
| `Phoenix-SM3-256s` | 签名 | 9.55 G | 3.54 s | 0.282 | 3.54 s | 100 (5 × 20) |
| `Phoenix-SM3-256s` | 验签 | 61.25 M | 22.7 ms | 44 | 22.7 ms | 140 (5 × 28) |
| `Phoenix-SM3-384f` | 密钥生成 | 113.88 M | 42.2 ms | 23.7 | 41.9 ms | 100 (5 × 20) |
| `Phoenix-SM3-384f` | 签名 | 3.29 G | 1.22 s | 0.819 | 1.2 s | 100 (5 × 20) |
| `Phoenix-SM3-384f` | 验签 | 61.33 M | 22.7 ms | 44 | 22.7 ms | 140 (5 × 28) |
| `Phoenix-SM3-384s` | 密钥生成 | 1.11 G | 413 ms | 2.42 | 412 ms | 100 (5 × 20) |
| `Phoenix-SM3-384s` | 签名 | 15.18 G | 5.63 s | 0.178 | 5.63 s | 65 (5 × 13) |
| `Phoenix-SM3-384s` | 验签 | 98.14 M | 36.4 ms | 27.5 | 36 ms | 100 (5 × 20) |
| `Phoenix-SM3-512f` | 密钥生成 | 225.35 M | 83.6 ms | 12 | 83.6 ms | 100 (5 × 20) |
| `Phoenix-SM3-512f` | 签名 | 5.54 G | 2.05 s | 0.487 | 2.05 s | 100 (5 × 20) |
| `Phoenix-SM3-512f` | 验签 | 122.27 M | 45.4 ms | 22 | 45 ms | 100 (5 × 20) |
| `Phoenix-SM3-512s` | 密钥生成 | 2.35 G | 870 ms | 1.15 | 870 ms | 100 (5 × 20) |
| `Phoenix-SM3-512s` | 签名 | 24.49 G | 9.09 s | 0.11 | 9.08 s | 40 (5 × 8) |
| `Phoenix-SM3-512s` | 验签 | 39.41 M | 14.6 ms | 68.4 | 14.5 ms | 220 (5 × 44) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Phoenix-SHAKE-128f` | 密钥生成 | 33000 | 1440 KiB | 1504 KiB |
| `Phoenix-SHAKE-128f` | 签名 | 33000 | 3472 KiB | 3540 KiB |
| `Phoenix-SHAKE-128f` | 验签 | 33000 | 1440 KiB | 1504 KiB |
| `Phoenix-SHAKE-128s` | 密钥生成 | 37128 | 1436 KiB | 1500 KiB |
| `Phoenix-SHAKE-128s` | 签名 | 37128 | 3464 KiB | 3528 KiB |
| `Phoenix-SHAKE-128s` | 验签 | 37128 | 1436 KiB | 1500 KiB |
| `Phoenix-SHAKE-192f` | 密钥生成 | 33584 | 1456 KiB | 1524 KiB |
| `Phoenix-SHAKE-192f` | 签名 | 33584 | 1456 KiB | 1520 KiB |
| `Phoenix-SHAKE-192f` | 验签 | 33584 | 1456 KiB | 1524 KiB |
| `Phoenix-SHAKE-192s` | 密钥生成 | 33512 | 1440 KiB | 1504 KiB |
| `Phoenix-SHAKE-192s` | 签名 | 33512 | 1440 KiB | 1508 KiB |
| `Phoenix-SHAKE-192s` | 验签 | 33512 | 1440 KiB | 1508 KiB |
| `Phoenix-SHAKE-256f` | 密钥生成 | 33616 | 1468 KiB | 1536 KiB |
| `Phoenix-SHAKE-256f` | 签名 | 33616 | 1472 KiB | 1536 KiB |
| `Phoenix-SHAKE-256f` | 验签 | 33616 | 1472 KiB | 1544 KiB |
| `Phoenix-SHAKE-256s` | 密钥生成 | 33472 | 1444 KiB | 1512 KiB |
| `Phoenix-SHAKE-256s` | 签名 | 33472 | 1448 KiB | 1516 KiB |
| `Phoenix-SHAKE-256s` | 验签 | 33472 | 1448 KiB | 1516 KiB |
| `Phoenix-SHAKE-384f` | 密钥生成 | 33872 | 1512 KiB | 1584 KiB |
| `Phoenix-SHAKE-384f` | 签名 | 33872 | 1516 KiB | 1580 KiB |
| `Phoenix-SHAKE-384f` | 验签 | 33872 | 1520 KiB | 1588 KiB |
| `Phoenix-SHAKE-384s` | 密钥生成 | 33896 | 1480 KiB | 1548 KiB |
| `Phoenix-SHAKE-384s` | 签名 | 33896 | 1484 KiB | 1548 KiB |
| `Phoenix-SHAKE-384s` | 验签 | 33896 | 1484 KiB | 1556 KiB |
| `Phoenix-SHAKE-512f` | 密钥生成 | 34144 | 3584 KiB | 3660 KiB |
| `Phoenix-SHAKE-512f` | 签名 | 34144 | 1572 KiB | 1636 KiB |
| `Phoenix-SHAKE-512f` | 验签 | 34144 | 3544 KiB | 3620 KiB |
| `Phoenix-SHAKE-512s` | 密钥生成 | 34024 | 1516 KiB | 1596 KiB |
| `Phoenix-SHAKE-512s` | 签名 | 34024 | 1532 KiB | 1596 KiB |
| `Phoenix-SHAKE-512s` | 验签 | 34024 | 1532 KiB | 1608 KiB |
| `Phoenix-SM3-128f` | 密钥生成 | 33128 | 1436 KiB | 1504 KiB |
| `Phoenix-SM3-128f` | 签名 | 33128 | 1440 KiB | 1504 KiB |
| `Phoenix-SM3-128f` | 验签 | 33128 | 1440 KiB | 1508 KiB |
| `Phoenix-SM3-128s` | 密钥生成 | 33056 | 1432 KiB | 1496 KiB |
| `Phoenix-SM3-128s` | 签名 | 33056 | 1432 KiB | 1496 KiB |
| `Phoenix-SM3-128s` | 验签 | 33056 | 1432 KiB | 1496 KiB |
| `Phoenix-SM3-192f` | 密钥生成 | 33744 | 1456 KiB | 1524 KiB |
| `Phoenix-SM3-192f` | 签名 | 33744 | 1460 KiB | 1524 KiB |
| `Phoenix-SM3-192f` | 验签 | 33744 | 1460 KiB | 1524 KiB |
| `Phoenix-SM3-192s` | 密钥生成 | 33680 | 3456 KiB | 3520 KiB |
| `Phoenix-SM3-192s` | 签名 | 33680 | 1440 KiB | 1504 KiB |
| `Phoenix-SM3-192s` | 验签 | 33680 | 1440 KiB | 1508 KiB |
| `Phoenix-SM3-256f` | 密钥生成 | 33704 | 3468 KiB | 3536 KiB |
| `Phoenix-SM3-256f` | 签名 | 33704 | 1472 KiB | 1540 KiB |
| `Phoenix-SM3-256f` | 验签 | 33704 | 3448 KiB | 3520 KiB |
| `Phoenix-SM3-256s` | 密钥生成 | 33536 | 1448 KiB | 1512 KiB |
| `Phoenix-SM3-256s` | 签名 | 33536 | 3476 KiB | 3540 KiB |
| `Phoenix-SM3-256s` | 验签 | 33536 | 1452 KiB | 1520 KiB |
| `Phoenix-SM3-384f` | 密钥生成 | 34116 | 1512 KiB | 1588 KiB |
| `Phoenix-SM3-384f` | 签名 | 34116 | 1524 KiB | 1588 KiB |
| `Phoenix-SM3-384f` | 验签 | 34116 | 1524 KiB | 1592 KiB |
| `Phoenix-SM3-384s` | 密钥生成 | 34116 | 1480 KiB | 1552 KiB |
| `Phoenix-SM3-384s` | 签名 | 34116 | 1488 KiB | 1552 KiB |
| `Phoenix-SM3-384s` | 验签 | 34116 | 3456 KiB | 3524 KiB |
| `Phoenix-SM3-512f` | 密钥生成 | 34132 | 1560 KiB | 1640 KiB |
| `Phoenix-SM3-512f` | 签名 | 34132 | 1572 KiB | 1640 KiB |
| `Phoenix-SM3-512f` | 验签 | 34132 | 1580 KiB | 1652 KiB |
| `Phoenix-SM3-512s` | 密钥生成 | 34100 | 3516 KiB | 3600 KiB |
| `Phoenix-SM3-512s` | 签名 | 34100 | 1536 KiB | 1604 KiB |
| `Phoenix-SM3-512s` | 验签 | 34100 | 1544 KiB | 1612 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Phoenix-SHAKE-128f` | 32 | 64 | 13670（最大值） |
| `Phoenix-SHAKE-128s` | 32 | 64 | 6258（最大值） |
| `Phoenix-SHAKE-192f` | 48 | 96 | 30766（最大值） |
| `Phoenix-SHAKE-192s` | 48 | 96 | 13332（最大值） |
| `Phoenix-SHAKE-256f` | 64 | 128 | 44906（最大值） |
| `Phoenix-SHAKE-256s` | 64 | 128 | 24618（最大值） |
| `Phoenix-SHAKE-384f` | 96 | 192 | 88442（最大值） |
| `Phoenix-SHAKE-384s` | 96 | 192 | 54726（最大值） |
| `Phoenix-SHAKE-512f` | 128 | 256 | 138454（最大值） |
| `Phoenix-SHAKE-512s` | 128 | 256 | 98476（最大值） |
| `Phoenix-SM3-128f` | 32 | 64 | 13670（最大值） |
| `Phoenix-SM3-128s` | 32 | 64 | 6258（最大值） |
| `Phoenix-SM3-192f` | 48 | 96 | 30766（最大值） |
| `Phoenix-SM3-192s` | 48 | 96 | 13332（最大值） |
| `Phoenix-SM3-256f` | 64 | 128 | 44906（最大值） |
| `Phoenix-SM3-256s` | 64 | 128 | 24618（最大值） |
| `Phoenix-SM3-384f` | 96 | 192 | 88442（最大值） |
| `Phoenix-SM3-384s` | 96 | 192 | 54726（最大值） |
| `Phoenix-SM3-512f` | 128 | 256 | 138454（最大值） |
| `Phoenix-SM3-512s` | 128 | 256 | 98476（最大值） |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**取决于实例**；SM3 参数集为混合实现（所有树哈希/PRF 采用自带 SM3，摘要/索引采用 pseudoXOF）；SHAKE 参数集使用基于 SHAKE 的 drng.c，绕过 ICCS。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Phoenix-SHAKE-128f` | 密钥生成 | 0.0% | 0.1% | drng 1 |
| `Phoenix-SHAKE-128f` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-128f` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SHAKE-128s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-128s` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-128s` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SHAKE-192f` | 密钥生成 | 0.0% | 0.1% | drng 1 |
| `Phoenix-SHAKE-192f` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-192f` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SHAKE-192s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-192s` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-192s` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SHAKE-256f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-256f` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-256f` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SHAKE-256s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-256s` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-256s` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SHAKE-384f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-384f` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-384f` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SHAKE-384s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-384s` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-384s` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SHAKE-512f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-512f` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-512f` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SHAKE-512s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-512s` | 签名 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SHAKE-512s` | 验签 | 0.0% | 0.0% | – |
| `Phoenix-SM3-128f` | 密钥生成 | 0.0% | 0.1% | drng 1 |
| `Phoenix-SM3-128f` | 签名 | 4.2% | 0.0% | drng 1, pseudoXOF 632 |
| `Phoenix-SM3-128f` | 验签 | 1.3% | 0.0% | pseudoXOF 20 |
| `Phoenix-SM3-128s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-128s` | 签名 | 5.3% | 0.0% | drng 1, pseudoXOF 1.3e+04 |
| `Phoenix-SM3-128s` | 验签 | 0.5% | 0.0% | pseudoXOF 13 |
| `Phoenix-SM3-192f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-192f` | 签名 | 0.3% | 0.0% | drng 1, pseudoXOF 146 |
| `Phoenix-SM3-192f` | 验签 | 0.7% | 0.0% | pseudoXOF 20 |
| `Phoenix-SM3-192s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-192s` | 签名 | 0.6% | 0.0% | drng 1, pseudoXOF 4.62e+03 |
| `Phoenix-SM3-192s` | 验签 | 0.2% | 0.0% | pseudoXOF 12 |
| `Phoenix-SM3-256f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-256f` | 签名 | 1.6% | 0.0% | drng 1, pseudoXOF 670 |
| `Phoenix-SM3-256f` | 验签 | 0.5% | 0.0% | pseudoXOF 19 |
| `Phoenix-SM3-256s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-256s` | 签名 | 12% | 0.0% | drng 1, pseudoXOF 4.97e+04 |
| `Phoenix-SM3-256s` | 验签 | 0.2% | 0.0% | pseudoXOF 14 |
| `Phoenix-SM3-384f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-384f` | 签名 | 0.0% | 0.0% | drng 1, pseudoXOF 19 |
| `Phoenix-SM3-384f` | 验签 | 0.3% | 0.0% | pseudoXOF 20 |
| `Phoenix-SM3-384s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-384s` | 签名 | 1.5% | 0.0% | drng 1, pseudoXOF 7.83e+03 |
| `Phoenix-SM3-384s` | 验签 | 0.2% | 0.0% | pseudoXOF 14 |
| `Phoenix-SM3-512f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-512f` | 签名 | 4.9% | 0.0% | drng 1, pseudoXOF 6.51e+03 |
| `Phoenix-SM3-512f` | 验签 | 0.2% | 0.0% | pseudoXOF 20 |
| `Phoenix-SM3-512s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-512s` | 签名 | 8.3% | 0.0% | drng 1, pseudoXOF 4.78e+04 |
| `Phoenix-SM3-512s` | 验签 | 0.5% | 0.0% | pseudoXOF 11 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Phoenix-SHAKE-128f` | KAT 日志（sha256 `6f0a351321cdd0f2…`） | `kat/sign-19/Phoenix-SHAKE-128f.log` |
| `Phoenix-SHAKE-128f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-128f__keygen.json` |
| `Phoenix-SHAKE-128f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-128f__sign.json` |
| `Phoenix-SHAKE-128f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-128f__verify.json` |
| `Phoenix-SHAKE-128f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128f__keygen.json` |
| `Phoenix-SHAKE-128f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128f__sign.json` |
| `Phoenix-SHAKE-128f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128f__verify.json` |
| `Phoenix-SHAKE-128s` | KAT 日志（sha256 `876cc489dedf674f…`） | `kat/sign-19/Phoenix-SHAKE-128s.log` |
| `Phoenix-SHAKE-128s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-128s__keygen.json` |
| `Phoenix-SHAKE-128s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-128s__sign.json` |
| `Phoenix-SHAKE-128s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-128s__verify.json` |
| `Phoenix-SHAKE-128s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128s__keygen.json` |
| `Phoenix-SHAKE-128s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128s__sign.json` |
| `Phoenix-SHAKE-128s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128s__verify.json` |
| `Phoenix-SHAKE-192f` | KAT 日志（sha256 `892831ab5c0196ca…`） | `kat/sign-19/Phoenix-SHAKE-192f.log` |
| `Phoenix-SHAKE-192f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-192f__keygen.json` |
| `Phoenix-SHAKE-192f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-192f__sign.json` |
| `Phoenix-SHAKE-192f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-192f__verify.json` |
| `Phoenix-SHAKE-192f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192f__keygen.json` |
| `Phoenix-SHAKE-192f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192f__sign.json` |
| `Phoenix-SHAKE-192f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192f__verify.json` |
| `Phoenix-SHAKE-192s` | KAT 日志（sha256 `ee8befb75da7df8f…`） | `kat/sign-19/Phoenix-SHAKE-192s.log` |
| `Phoenix-SHAKE-192s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-192s__keygen.json` |
| `Phoenix-SHAKE-192s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-192s__sign.json` |
| `Phoenix-SHAKE-192s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-192s__verify.json` |
| `Phoenix-SHAKE-192s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192s__keygen.json` |
| `Phoenix-SHAKE-192s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192s__sign.json` |
| `Phoenix-SHAKE-192s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192s__verify.json` |
| `Phoenix-SHAKE-256f` | KAT 日志（sha256 `5de05d3ecc832bd6…`） | `kat/sign-19/Phoenix-SHAKE-256f.log` |
| `Phoenix-SHAKE-256f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-256f__keygen.json` |
| `Phoenix-SHAKE-256f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-256f__sign.json` |
| `Phoenix-SHAKE-256f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-256f__verify.json` |
| `Phoenix-SHAKE-256f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256f__keygen.json` |
| `Phoenix-SHAKE-256f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256f__sign.json` |
| `Phoenix-SHAKE-256f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256f__verify.json` |
| `Phoenix-SHAKE-256s` | KAT 日志（sha256 `c7f22fa5a3a7533d…`） | `kat/sign-19/Phoenix-SHAKE-256s.log` |
| `Phoenix-SHAKE-256s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-256s__keygen.json` |
| `Phoenix-SHAKE-256s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-256s__sign.json` |
| `Phoenix-SHAKE-256s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-256s__verify.json` |
| `Phoenix-SHAKE-256s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256s__keygen.json` |
| `Phoenix-SHAKE-256s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256s__sign.json` |
| `Phoenix-SHAKE-256s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256s__verify.json` |
| `Phoenix-SHAKE-384f` | KAT 日志（sha256 `1ffa929a8064d65c…`） | `kat/sign-19/Phoenix-SHAKE-384f.log` |
| `Phoenix-SHAKE-384f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-384f__keygen.json` |
| `Phoenix-SHAKE-384f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-384f__sign.json` |
| `Phoenix-SHAKE-384f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-384f__verify.json` |
| `Phoenix-SHAKE-384f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384f__keygen.json` |
| `Phoenix-SHAKE-384f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384f__sign.json` |
| `Phoenix-SHAKE-384f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384f__verify.json` |
| `Phoenix-SHAKE-384s` | KAT 日志（sha256 `3e7b1da4a4cfe205…`） | `kat/sign-19/Phoenix-SHAKE-384s.log` |
| `Phoenix-SHAKE-384s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-384s__keygen.json` |
| `Phoenix-SHAKE-384s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-384s__sign.json` |
| `Phoenix-SHAKE-384s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-384s__verify.json` |
| `Phoenix-SHAKE-384s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384s__keygen.json` |
| `Phoenix-SHAKE-384s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384s__sign.json` |
| `Phoenix-SHAKE-384s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384s__verify.json` |
| `Phoenix-SHAKE-512f` | KAT 日志（sha256 `ac36f5d11b73fc40…`） | `kat/sign-19/Phoenix-SHAKE-512f.log` |
| `Phoenix-SHAKE-512f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-512f__keygen.json` |
| `Phoenix-SHAKE-512f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-512f__sign.json` |
| `Phoenix-SHAKE-512f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-512f__verify.json` |
| `Phoenix-SHAKE-512f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512f__keygen.json` |
| `Phoenix-SHAKE-512f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512f__sign.json` |
| `Phoenix-SHAKE-512f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512f__verify.json` |
| `Phoenix-SHAKE-512s` | KAT 日志（sha256 `e5d33df2de6e0622…`） | `kat/sign-19/Phoenix-SHAKE-512s.log` |
| `Phoenix-SHAKE-512s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-512s__keygen.json` |
| `Phoenix-SHAKE-512s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-512s__sign.json` |
| `Phoenix-SHAKE-512s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-512s__verify.json` |
| `Phoenix-SHAKE-512s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512s__keygen.json` |
| `Phoenix-SHAKE-512s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512s__sign.json` |
| `Phoenix-SHAKE-512s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512s__verify.json` |
| `Phoenix-SM3-128f` | KAT 日志（sha256 `211d8fba90bb5f0c…`） | `kat/sign-19/Phoenix-SM3-128f.log` |
| `Phoenix-SM3-128f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-128f__keygen.json` |
| `Phoenix-SM3-128f` | 签名计时 | `records/sign-19/Phoenix-SM3-128f__sign.json` |
| `Phoenix-SM3-128f` | 验签计时 | `records/sign-19/Phoenix-SM3-128f__verify.json` |
| `Phoenix-SM3-128f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-128f__keygen.json` |
| `Phoenix-SM3-128f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-128f__sign.json` |
| `Phoenix-SM3-128f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-128f__verify.json` |
| `Phoenix-SM3-128s` | KAT 日志（sha256 `0412843401341c36…`） | `kat/sign-19/Phoenix-SM3-128s.log` |
| `Phoenix-SM3-128s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-128s__keygen.json` |
| `Phoenix-SM3-128s` | 签名计时 | `records/sign-19/Phoenix-SM3-128s__sign.json` |
| `Phoenix-SM3-128s` | 验签计时 | `records/sign-19/Phoenix-SM3-128s__verify.json` |
| `Phoenix-SM3-128s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-128s__keygen.json` |
| `Phoenix-SM3-128s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-128s__sign.json` |
| `Phoenix-SM3-128s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-128s__verify.json` |
| `Phoenix-SM3-192f` | KAT 日志（sha256 `53b10b21f7ebc6f6…`） | `kat/sign-19/Phoenix-SM3-192f.log` |
| `Phoenix-SM3-192f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-192f__keygen.json` |
| `Phoenix-SM3-192f` | 签名计时 | `records/sign-19/Phoenix-SM3-192f__sign.json` |
| `Phoenix-SM3-192f` | 验签计时 | `records/sign-19/Phoenix-SM3-192f__verify.json` |
| `Phoenix-SM3-192f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-192f__keygen.json` |
| `Phoenix-SM3-192f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-192f__sign.json` |
| `Phoenix-SM3-192f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-192f__verify.json` |
| `Phoenix-SM3-192s` | KAT 日志（sha256 `fde50ceeae650343…`） | `kat/sign-19/Phoenix-SM3-192s.log` |
| `Phoenix-SM3-192s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-192s__keygen.json` |
| `Phoenix-SM3-192s` | 签名计时 | `records/sign-19/Phoenix-SM3-192s__sign.json` |
| `Phoenix-SM3-192s` | 验签计时 | `records/sign-19/Phoenix-SM3-192s__verify.json` |
| `Phoenix-SM3-192s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-192s__keygen.json` |
| `Phoenix-SM3-192s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-192s__sign.json` |
| `Phoenix-SM3-192s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-192s__verify.json` |
| `Phoenix-SM3-256f` | KAT 日志（sha256 `9104a8928a4a0464…`） | `kat/sign-19/Phoenix-SM3-256f.log` |
| `Phoenix-SM3-256f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-256f__keygen.json` |
| `Phoenix-SM3-256f` | 签名计时 | `records/sign-19/Phoenix-SM3-256f__sign.json` |
| `Phoenix-SM3-256f` | 验签计时 | `records/sign-19/Phoenix-SM3-256f__verify.json` |
| `Phoenix-SM3-256f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-256f__keygen.json` |
| `Phoenix-SM3-256f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-256f__sign.json` |
| `Phoenix-SM3-256f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-256f__verify.json` |
| `Phoenix-SM3-256s` | KAT 日志（sha256 `53625297f3173252…`） | `kat/sign-19/Phoenix-SM3-256s.log` |
| `Phoenix-SM3-256s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-256s__keygen.json` |
| `Phoenix-SM3-256s` | 签名计时 | `records/sign-19/Phoenix-SM3-256s__sign.json` |
| `Phoenix-SM3-256s` | 验签计时 | `records/sign-19/Phoenix-SM3-256s__verify.json` |
| `Phoenix-SM3-256s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-256s__keygen.json` |
| `Phoenix-SM3-256s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-256s__sign.json` |
| `Phoenix-SM3-256s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-256s__verify.json` |
| `Phoenix-SM3-384f` | KAT 日志（sha256 `fb913fa1c6f5efd9…`） | `kat/sign-19/Phoenix-SM3-384f.log` |
| `Phoenix-SM3-384f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-384f__keygen.json` |
| `Phoenix-SM3-384f` | 签名计时 | `records/sign-19/Phoenix-SM3-384f__sign.json` |
| `Phoenix-SM3-384f` | 验签计时 | `records/sign-19/Phoenix-SM3-384f__verify.json` |
| `Phoenix-SM3-384f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-384f__keygen.json` |
| `Phoenix-SM3-384f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-384f__sign.json` |
| `Phoenix-SM3-384f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-384f__verify.json` |
| `Phoenix-SM3-384s` | KAT 日志（sha256 `e5ac969bc4562bbe…`） | `kat/sign-19/Phoenix-SM3-384s.log` |
| `Phoenix-SM3-384s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-384s__keygen.json` |
| `Phoenix-SM3-384s` | 签名计时 | `records/sign-19/Phoenix-SM3-384s__sign.json` |
| `Phoenix-SM3-384s` | 验签计时 | `records/sign-19/Phoenix-SM3-384s__verify.json` |
| `Phoenix-SM3-384s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-384s__keygen.json` |
| `Phoenix-SM3-384s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-384s__sign.json` |
| `Phoenix-SM3-384s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-384s__verify.json` |
| `Phoenix-SM3-512f` | KAT 日志（sha256 `535501cec023a9d9…`） | `kat/sign-19/Phoenix-SM3-512f.log` |
| `Phoenix-SM3-512f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-512f__keygen.json` |
| `Phoenix-SM3-512f` | 签名计时 | `records/sign-19/Phoenix-SM3-512f__sign.json` |
| `Phoenix-SM3-512f` | 验签计时 | `records/sign-19/Phoenix-SM3-512f__verify.json` |
| `Phoenix-SM3-512f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-512f__keygen.json` |
| `Phoenix-SM3-512f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-512f__sign.json` |
| `Phoenix-SM3-512f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-512f__verify.json` |
| `Phoenix-SM3-512s` | KAT 日志（sha256 `8f6bea2945a6180f…`） | `kat/sign-19/Phoenix-SM3-512s.log` |
| `Phoenix-SM3-512s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-512s__keygen.json` |
| `Phoenix-SM3-512s` | 签名计时 | `records/sign-19/Phoenix-SM3-512s__sign.json` |
| `Phoenix-SM3-512s` | 验签计时 | `records/sign-19/Phoenix-SM3-512s__verify.json` |
| `Phoenix-SM3-512s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-512s__keygen.json` |
| `Phoenix-SM3-512s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-512s__sign.json` |
| `Phoenix-SM3-512s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
