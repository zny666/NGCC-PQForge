# sign-05 Chinith：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-05` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076774162432.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Chinith
- 测量的实现版本：参考实现
- 参数集：`sm4th_d3_128f_loose`, `sm4th_d3_128f_tight`, `sm4th_d3_128s_loose`, `sm4th_d3_128s_tight`, `sm4th_em_d2_128f_loose`, `sm4th_em_d2_128f_tight`, `sm4th_em_d2_128s_loose`, `sm4th_em_d2_128s_tight`, `ublockith_d3_256f`, `ublockith_d3_256s`, `ublockith_em_d3_256f`, `ublockith_em_d3_256s`, `vistrutith_d3_512f`, `vistrutith_d3_512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-05/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `sm4th_d3_128f_loose` | 指南配置 | 通过 |
| `sm4th_d3_128f_tight` | 指南配置 | 通过 |
| `sm4th_d3_128s_loose` | 指南配置 | 通过 |
| `sm4th_d3_128s_tight` | 指南配置 | 通过 |
| `sm4th_em_d2_128f_loose` | 指南配置 | 通过 |
| `sm4th_em_d2_128f_tight` | 指南配置 | 通过 |
| `sm4th_em_d2_128s_loose` | 指南配置 | 通过 |
| `sm4th_em_d2_128s_tight` | 指南配置 | 通过 |
| `ublockith_d3_256f` | 指南配置 | 通过 |
| `ublockith_d3_256s` | 指南配置 | 通过 |
| `ublockith_em_d3_256f` | 指南配置 | 通过 |
| `ublockith_em_d3_256s` | 指南配置 | 通过 |
| `vistrutith_d3_512f` | 指南配置 | 通过 |
| `vistrutith_d3_512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `sm4th_d3_128f_loose` | 密钥生成 | 11.2 k | 4.17 µs | 2.4e+05 | 4.09 µs | 100000 (5 × 20000) |
| `sm4th_d3_128f_loose` | 签名 | 95.61 M | 35.5 ms | 28.2 | 35.5 ms | 100 (5 × 20) |
| `sm4th_d3_128f_loose` | 验签 | 63.93 M | 23.7 ms | 42.2 | 23.7 ms | 135 (5 × 27) |
| `sm4th_d3_128f_tight` | 密钥生成 | 11.0 k | 4.09 µs | 2.45e+05 | 4.09 µs | 100000 (5 × 20000) |
| `sm4th_d3_128f_tight` | 签名 | 228.82 M | 84.9 ms | 11.8 | 84.9 ms | 100 (5 × 20) |
| `sm4th_d3_128f_tight` | 验签 | 135.98 M | 50.4 ms | 19.8 | 50.3 ms | 100 (5 × 20) |
| `sm4th_d3_128s_loose` | 密钥生成 | 11.0 k | 4.1 µs | 2.44e+05 | 4.09 µs | 100000 (5 × 20000) |
| `sm4th_d3_128s_loose` | 签名 | 275.70 M | 102 ms | 9.77 | 102 ms | 100 (5 × 20) |
| `sm4th_d3_128s_loose` | 验签 | 227.64 M | 84.5 ms | 11.8 | 84.5 ms | 100 (5 × 20) |
| `sm4th_d3_128s_tight` | 密钥生成 | 11.1 k | 4.13 µs | 2.42e+05 | 4.09 µs | 100000 (5 × 20000) |
| `sm4th_d3_128s_tight` | 签名 | 398.34 M | 148 ms | 6.77 | 147 ms | 100 (5 × 20) |
| `sm4th_d3_128s_tight` | 验签 | 296.32 M | 110 ms | 9.09 | 110 ms | 100 (5 × 20) |
| `sm4th_em_d2_128f_loose` | 密钥生成 | 11.0 k | 4.09 µs | 2.44e+05 | 4.09 µs | 100000 (5 × 20000) |
| `sm4th_em_d2_128f_loose` | 签名 | 24.05 M | 8.92 ms | 112 | 8.92 ms | 350 (5 × 70) |
| `sm4th_em_d2_128f_loose` | 验签 | 22.86 M | 8.48 ms | 118 | 8.46 ms | 375 (5 × 75) |
| `sm4th_em_d2_128f_tight` | 密钥生成 | 11.0 k | 4.1 µs | 2.44e+05 | 4.09 µs | 100000 (5 × 20000) |
| `sm4th_em_d2_128f_tight` | 签名 | 29.55 M | 11 ms | 91.1 | 11 ms | 270 (5 × 54) |
| `sm4th_em_d2_128f_tight` | 验签 | 28.23 M | 10.5 ms | 95.4 | 10.5 ms | 305 (5 × 61) |
| `sm4th_em_d2_128s_loose` | 密钥生成 | 11.0 k | 4.09 µs | 2.44e+05 | 4.09 µs | 100000 (5 × 20000) |
| `sm4th_em_d2_128s_loose` | 签名 | 160.24 M | 59.5 ms | 16.8 | 59 ms | 100 (5 × 20) |
| `sm4th_em_d2_128s_loose` | 验签 | 149.64 M | 55.5 ms | 18 | 55.2 ms | 100 (5 × 20) |
| `sm4th_em_d2_128s_tight` | 密钥生成 | 11.0 k | 4.09 µs | 2.44e+05 | 4.09 µs | 100000 (5 × 20000) |
| `sm4th_em_d2_128s_tight` | 签名 | 178.73 M | 66.4 ms | 15.1 | 66.2 ms | 100 (5 × 20) |
| `sm4th_em_d2_128s_tight` | 验签 | 169.37 M | 62.8 ms | 15.9 | 62.5 ms | 100 (5 × 20) |
| `ublockith_d3_256f` | 密钥生成 | 14.1 k | 5.22 µs | 1.92e+05 | 5.22 µs | 100000 (5 × 20000) |
| `ublockith_d3_256f` | 签名 | 469.86 M | 174 ms | 5.74 | 174 ms | 100 (5 × 20) |
| `ublockith_d3_256f` | 验签 | 572.71 M | 212 ms | 4.71 | 212 ms | 100 (5 × 20) |
| `ublockith_d3_256s` | 密钥生成 | 14.1 k | 5.22 µs | 1.92e+05 | 5.22 µs | 100000 (5 × 20000) |
| `ublockith_d3_256s` | 签名 | 1.01 G | 374 ms | 2.68 | 374 ms | 100 (5 × 20) |
| `ublockith_d3_256s` | 验签 | 1.11 G | 413 ms | 2.42 | 413 ms | 100 (5 × 20) |
| `ublockith_em_d3_256f` | 密钥生成 | 14.2 k | 5.27 µs | 1.9e+05 | 5.23 µs | 100000 (5 × 20000) |
| `ublockith_em_d3_256f` | 签名 | 351.83 M | 131 ms | 7.66 | 131 ms | 100 (5 × 20) |
| `ublockith_em_d3_256f` | 验签 | 429.75 M | 159 ms | 6.27 | 160 ms | 100 (5 × 20) |
| `ublockith_em_d3_256s` | 密钥生成 | 14.1 k | 5.23 µs | 1.91e+05 | 5.23 µs | 100000 (5 × 20000) |
| `ublockith_em_d3_256s` | 签名 | 825.61 M | 306 ms | 3.26 | 304 ms | 100 (5 × 20) |
| `ublockith_em_d3_256s` | 验签 | 883.88 M | 328 ms | 3.05 | 327 ms | 100 (5 × 20) |
| `vistrutith_d3_512f` | 密钥生成 | 14.5 k | 5.37 µs | 1.86e+05 | 5.37 µs | 100000 (5 × 20000) |
| `vistrutith_d3_512f` | 签名 | 6.02 G | 2.23 s | 0.448 | 2.23 s | 100 (5 × 20) |
| `vistrutith_d3_512f` | 验签 | 4.95 G | 1.84 s | 0.544 | 1.84 s | 100 (5 × 20) |
| `vistrutith_d3_512s` | 密钥生成 | 14.5 k | 5.37 µs | 1.86e+05 | 5.37 µs | 100000 (5 × 20000) |
| `vistrutith_d3_512s` | 签名 | 10.40 G | 3.86 s | 0.259 | 3.86 s | 95 (5 × 19) |
| `vistrutith_d3_512s` | 验签 | 9.37 G | 3.48 s | 0.287 | 3.46 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `sm4th_d3_128f_loose` | 密钥生成 | 130324 | 1488 KiB | 1552 KiB |
| `sm4th_d3_128f_loose` | 签名 | 130324 | 1488 KiB | 4928 KiB |
| `sm4th_d3_128f_loose` | 验签 | 130324 | 3800 KiB | 4768 KiB |
| `sm4th_d3_128f_tight` | 密钥生成 | 173052 | 1516 KiB | 1580 KiB |
| `sm4th_d3_128f_tight` | 签名 | 173052 | 1516 KiB | 6268 KiB |
| `sm4th_d3_128f_tight` | 验签 | 173052 | 4380 KiB | 5608 KiB |
| `sm4th_d3_128s_loose` | 密钥生成 | 130324 | 1484 KiB | 1548 KiB |
| `sm4th_d3_128s_loose` | 签名 | 130324 | 1488 KiB | 12456 KiB |
| `sm4th_d3_128s_loose` | 验签 | 130324 | 4156 KiB | 12424 KiB |
| `sm4th_d3_128s_tight` | 密钥生成 | 173052 | 1512 KiB | 1576 KiB |
| `sm4th_d3_128s_tight` | 签名 | 173052 | 1516 KiB | 17648 KiB |
| `sm4th_d3_128s_tight` | 验签 | 173052 | 4836 KiB | 17304 KiB |
| `sm4th_em_d2_128f_loose` | 密钥生成 | 91700 | 1480 KiB | 1544 KiB |
| `sm4th_em_d2_128f_loose` | 签名 | 91700 | 1480 KiB | 3816 KiB |
| `sm4th_em_d2_128f_loose` | 验签 | 91700 | 3888 KiB | 4160 KiB |
| `sm4th_em_d2_128f_tight` | 密钥生成 | 121084 | 1512 KiB | 1576 KiB |
| `sm4th_em_d2_128f_tight` | 签名 | 121084 | 1512 KiB | 4656 KiB |
| `sm4th_em_d2_128f_tight` | 验签 | 121084 | 4128 KiB | 4688 KiB |
| `sm4th_em_d2_128s_loose` | 密钥生成 | 91700 | 1476 KiB | 1540 KiB |
| `sm4th_em_d2_128s_loose` | 签名 | 91700 | 1476 KiB | 9716 KiB |
| `sm4th_em_d2_128s_loose` | 验签 | 91700 | 3880 KiB | 9896 KiB |
| `sm4th_em_d2_128s_tight` | 密钥生成 | 121084 | 1508 KiB | 1572 KiB |
| `sm4th_em_d2_128s_tight` | 签名 | 121084 | 1508 KiB | 18004 KiB |
| `sm4th_em_d2_128s_tight` | 验签 | 121084 | 5508 KiB | 13832 KiB |
| `ublockith_d3_256f` | 密钥生成 | 126944 | 1532 KiB | 1612 KiB |
| `ublockith_d3_256f` | 签名 | 126944 | 1548 KiB | 10900 KiB |
| `ublockith_d3_256f` | 验签 | 126944 | 5064 KiB | 14460 KiB |
| `ublockith_d3_256s` | 密钥生成 | 118184 | 1512 KiB | 1592 KiB |
| `ublockith_d3_256s` | 签名 | 118184 | 1532 KiB | 18264 KiB |
| `ublockith_d3_256s` | 验签 | 118184 | 8488 KiB | 19636 KiB |
| `ublockith_em_d3_256f` | 密钥生成 | 121672 | 1520 KiB | 1600 KiB |
| `ublockith_em_d3_256f` | 签名 | 121672 | 1532 KiB | 5268 KiB |
| `ublockith_em_d3_256f` | 验签 | 121672 | 5096 KiB | 5712 KiB |
| `ublockith_em_d3_256s` | 密钥生成 | 121672 | 1516 KiB | 1596 KiB |
| `ublockith_em_d3_256s` | 签名 | 121672 | 1532 KiB | 18212 KiB |
| `ublockith_em_d3_256s` | 验签 | 121672 | 7952 KiB | 18256 KiB |
| `vistrutith_d3_512f` | 密钥生成 | 144896 | 1624 KiB | 1696 KiB |
| `vistrutith_d3_512f` | 签名 | 144896 | 1628 KiB | 10884 KiB |
| `vistrutith_d3_512f` | 验签 | 144896 | 6212 KiB | 10996 KiB |
| `vistrutith_d3_512s` | 密钥生成 | 144896 | 1604 KiB | 1676 KiB |
| `vistrutith_d3_512s` | 签名 | 144896 | 1612 KiB | 57348 KiB |
| `vistrutith_d3_512s` | 验签 | 144896 | 13476 KiB | 65088 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `sm4th_d3_128f_loose` | 32 | 32 | 6724 |
| `sm4th_d3_128f_tight` | 32 | 32 | 11864 |
| `sm4th_d3_128s_loose` | 32 | 32 | 5056 |
| `sm4th_d3_128s_tight` | 32 | 32 | 9176 |
| `sm4th_em_d2_128f_loose` | 32 | 32 | 4932 |
| `sm4th_em_d2_128f_tight` | 32 | 32 | 9450 |
| `sm4th_em_d2_128s_loose` | 32 | 32 | 3818 |
| `sm4th_em_d2_128s_tight` | 32 | 32 | 7556 |
| `ublockith_d3_256f` | 64 | 64 | 31556 |
| `ublockith_d3_256s` | 64 | 64 | 24144 |
| `ublockith_em_d3_256f` | 64 | 64 | 25028 |
| `ublockith_em_d3_256s` | 64 | 64 | 19056 |
| `vistrutith_d3_512f` | 128 | 128 | 106788 |
| `vistrutith_d3_512s` | 128 | 128 | 83004 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**混合**；随机预言机通过 ICCS 实现，种子树/VOLE 的 PRG 通过 SM4 / Ballet / Vistrutah 实现。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `sm4th_d3_128f_loose` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_d3_128f_loose` | 签名 | 3.6% | 0.0% | drng 1, pseudoXOF 2, sm3hash 434 |
| `sm4th_d3_128f_loose` | 验签 | 3.7% | 0.0% | pseudoXOF 2, sm3hash 20 |
| `sm4th_d3_128f_tight` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_d3_128f_tight` | 签名 | 4.7% | 0.0% | drng 1, pseudoXOF 2, pseudohash 23, sm3hash 497 |
| `sm4th_d3_128f_tight` | 验签 | 7.1% | 0.0% | pseudoXOF 2, pseudohash 22, sm3hash 3 |
| `sm4th_d3_128s_loose` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_d3_128s_loose` | 签名 | 12% | 0.0% | drng 1, pseudoXOF 2, sm3hash 6.82e+03 |
| `sm4th_d3_128s_loose` | 验签 | 6.3% | 0.0% | pseudoXOF 2, sm3hash 15 |
| `sm4th_d3_128s_tight` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_d3_128s_tight` | 签名 | 20% | 0.0% | drng 1, pseudoXOF 2, pseudohash 16, sm3hash 3.04e+03 |
| `sm4th_d3_128s_tight` | 验签 | 24% | 0.0% | pseudoXOF 2, pseudohash 15, sm3hash 3 |
| `sm4th_em_d2_128f_loose` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_em_d2_128f_loose` | 签名 | 13% | 0.0% | drng 1, pseudoXOF 322, sm3hash 19 |
| `sm4th_em_d2_128f_loose` | 验签 | 10% | 0.0% | pseudoXOF 4, sm3hash 18 |
| `sm4th_em_d2_128f_tight` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_em_d2_128f_tight` | 签名 | 34% | 0.0% | drng 1, pseudoXOF 298, pseudohash 23, sm3hash 2 |
| `sm4th_em_d2_128f_tight` | 验签 | 33% | 0.0% | pseudoXOF 3, pseudohash 22, sm3hash 2 |
| `sm4th_em_d2_128s_loose` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_em_d2_128s_loose` | 签名 | 15% | 0.0% | drng 1, pseudoXOF 3.58e+03, sm3hash 14 |
| `sm4th_em_d2_128s_loose` | 验签 | 10% | 0.0% | pseudoXOF 4, sm3hash 13 |
| `sm4th_em_d2_128s_tight` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_em_d2_128s_tight` | 签名 | 45% | 0.0% | drng 1, pseudoXOF 3.13e+03, pseudohash 16, sm3hash 2 |
| `sm4th_em_d2_128s_tight` | 验签 | 42% | 0.0% | pseudoXOF 3, pseudohash 15, sm3hash 2 |
| `ublockith_d3_256f` | 密钥生成 | 0.0% | 69% | drng 2.34 |
| `ublockith_d3_256f` | 签名 | 4.8% | 0.0% | drng 1, pseudoXOF 2, pseudohash 35, sm3hash 144 |
| `ublockith_d3_256f` | 验签 | 3.9% | 0.0% | pseudoXOF 2, pseudohash 34, sm3hash 2 |
| `ublockith_d3_256s` | 密钥生成 | 0.0% | 69% | drng 2.34 |
| `ublockith_d3_256s` | 签名 | 16% | 0.0% | drng 1, pseudoXOF 2, pseudohash 25, sm3hash 45 |
| `ublockith_d3_256s` | 验签 | 14% | 0.0% | pseudoXOF 2, pseudohash 24, sm3hash 2 |
| `ublockith_em_d3_256f` | 密钥生成 | 0.0% | 69% | drng 2.34 |
| `ublockith_em_d3_256f` | 签名 | 6.4% | 0.0% | drng 1, pseudoXOF 2, pseudohash 35, sm3hash 369 |
| `ublockith_em_d3_256f` | 验签 | 4.9% | 0.0% | pseudoXOF 2, pseudohash 34, sm3hash 2 |
| `ublockith_em_d3_256s` | 密钥生成 | 0.0% | 69% | drng 2.34 |
| `ublockith_em_d3_256s` | 签名 | 22% | 0.0% | drng 1, pseudoXOF 2, pseudohash 25, sm3hash 4.91e+03 |
| `ublockith_em_d3_256s` | 验签 | 18% | 0.0% | pseudoXOF 2, pseudohash 24, sm3hash 2 |
| `vistrutith_d3_512f` | 密钥生成 | 0.0% | 89% | drng 2.34 |
| `vistrutith_d3_512f` | 签名 | 1.7% | 0.0% | drng 1, pseudoXOF 2, pseudohash 123, sm3hash 1 |
| `vistrutith_d3_512f` | 验签 | 2.0% | 0.0% | pseudoXOF 2, pseudohash 67, sm3hash 1 |
| `vistrutith_d3_512s` | 密钥生成 | 0.0% | 89% | drng 2.34 |
| `vistrutith_d3_512s` | 签名 | 6.9% | 0.0% | drng 1, pseudoXOF 2, pseudohash 79, sm3hash 1 |
| `vistrutith_d3_512s` | 验签 | 7.7% | 0.0% | pseudoXOF 2, pseudohash 47, sm3hash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `sm4th_d3_128f_loose` | KAT 日志（sha256 `0a6dd03a6796f619…`） | `kat/sign-05/sm4th_d3_128f_loose.log` |
| `sm4th_d3_128f_loose` | 密钥生成计时 | `records/sign-05/sm4th_d3_128f_loose__keygen.json` |
| `sm4th_d3_128f_loose` | 签名计时 | `records/sign-05/sm4th_d3_128f_loose__sign.json` |
| `sm4th_d3_128f_loose` | 验签计时 | `records/sign-05/sm4th_d3_128f_loose__verify.json` |
| `sm4th_d3_128f_loose` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_d3_128f_loose__keygen.json` |
| `sm4th_d3_128f_loose` | 签名哈希剖析 | `profile/sign-05/sm4th_d3_128f_loose__sign.json` |
| `sm4th_d3_128f_loose` | 验签哈希剖析 | `profile/sign-05/sm4th_d3_128f_loose__verify.json` |
| `sm4th_d3_128f_tight` | KAT 日志（sha256 `23a9d5c681a21b49…`） | `kat/sign-05/sm4th_d3_128f_tight.log` |
| `sm4th_d3_128f_tight` | 密钥生成计时 | `records/sign-05/sm4th_d3_128f_tight__keygen.json` |
| `sm4th_d3_128f_tight` | 签名计时 | `records/sign-05/sm4th_d3_128f_tight__sign.json` |
| `sm4th_d3_128f_tight` | 验签计时 | `records/sign-05/sm4th_d3_128f_tight__verify.json` |
| `sm4th_d3_128f_tight` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_d3_128f_tight__keygen.json` |
| `sm4th_d3_128f_tight` | 签名哈希剖析 | `profile/sign-05/sm4th_d3_128f_tight__sign.json` |
| `sm4th_d3_128f_tight` | 验签哈希剖析 | `profile/sign-05/sm4th_d3_128f_tight__verify.json` |
| `sm4th_d3_128s_loose` | KAT 日志（sha256 `b944341360b834cf…`） | `kat/sign-05/sm4th_d3_128s_loose.log` |
| `sm4th_d3_128s_loose` | 密钥生成计时 | `records/sign-05/sm4th_d3_128s_loose__keygen.json` |
| `sm4th_d3_128s_loose` | 签名计时 | `records/sign-05/sm4th_d3_128s_loose__sign.json` |
| `sm4th_d3_128s_loose` | 验签计时 | `records/sign-05/sm4th_d3_128s_loose__verify.json` |
| `sm4th_d3_128s_loose` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_d3_128s_loose__keygen.json` |
| `sm4th_d3_128s_loose` | 签名哈希剖析 | `profile/sign-05/sm4th_d3_128s_loose__sign.json` |
| `sm4th_d3_128s_loose` | 验签哈希剖析 | `profile/sign-05/sm4th_d3_128s_loose__verify.json` |
| `sm4th_d3_128s_tight` | KAT 日志（sha256 `76775c7acb73bd28…`） | `kat/sign-05/sm4th_d3_128s_tight.log` |
| `sm4th_d3_128s_tight` | 密钥生成计时 | `records/sign-05/sm4th_d3_128s_tight__keygen.json` |
| `sm4th_d3_128s_tight` | 签名计时 | `records/sign-05/sm4th_d3_128s_tight__sign.json` |
| `sm4th_d3_128s_tight` | 验签计时 | `records/sign-05/sm4th_d3_128s_tight__verify.json` |
| `sm4th_d3_128s_tight` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_d3_128s_tight__keygen.json` |
| `sm4th_d3_128s_tight` | 签名哈希剖析 | `profile/sign-05/sm4th_d3_128s_tight__sign.json` |
| `sm4th_d3_128s_tight` | 验签哈希剖析 | `profile/sign-05/sm4th_d3_128s_tight__verify.json` |
| `sm4th_em_d2_128f_loose` | KAT 日志（sha256 `5a000b036323042f…`） | `kat/sign-05/sm4th_em_d2_128f_loose.log` |
| `sm4th_em_d2_128f_loose` | 密钥生成计时 | `records/sign-05/sm4th_em_d2_128f_loose__keygen.json` |
| `sm4th_em_d2_128f_loose` | 签名计时 | `records/sign-05/sm4th_em_d2_128f_loose__sign.json` |
| `sm4th_em_d2_128f_loose` | 验签计时 | `records/sign-05/sm4th_em_d2_128f_loose__verify.json` |
| `sm4th_em_d2_128f_loose` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_loose__keygen.json` |
| `sm4th_em_d2_128f_loose` | 签名哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_loose__sign.json` |
| `sm4th_em_d2_128f_loose` | 验签哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_loose__verify.json` |
| `sm4th_em_d2_128f_tight` | KAT 日志（sha256 `660ef19b7aa92d7c…`） | `kat/sign-05/sm4th_em_d2_128f_tight.log` |
| `sm4th_em_d2_128f_tight` | 密钥生成计时 | `records/sign-05/sm4th_em_d2_128f_tight__keygen.json` |
| `sm4th_em_d2_128f_tight` | 签名计时 | `records/sign-05/sm4th_em_d2_128f_tight__sign.json` |
| `sm4th_em_d2_128f_tight` | 验签计时 | `records/sign-05/sm4th_em_d2_128f_tight__verify.json` |
| `sm4th_em_d2_128f_tight` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_tight__keygen.json` |
| `sm4th_em_d2_128f_tight` | 签名哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_tight__sign.json` |
| `sm4th_em_d2_128f_tight` | 验签哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_tight__verify.json` |
| `sm4th_em_d2_128s_loose` | KAT 日志（sha256 `de575cde44ba3bcb…`） | `kat/sign-05/sm4th_em_d2_128s_loose.log` |
| `sm4th_em_d2_128s_loose` | 密钥生成计时 | `records/sign-05/sm4th_em_d2_128s_loose__keygen.json` |
| `sm4th_em_d2_128s_loose` | 签名计时 | `records/sign-05/sm4th_em_d2_128s_loose__sign.json` |
| `sm4th_em_d2_128s_loose` | 验签计时 | `records/sign-05/sm4th_em_d2_128s_loose__verify.json` |
| `sm4th_em_d2_128s_loose` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_loose__keygen.json` |
| `sm4th_em_d2_128s_loose` | 签名哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_loose__sign.json` |
| `sm4th_em_d2_128s_loose` | 验签哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_loose__verify.json` |
| `sm4th_em_d2_128s_tight` | KAT 日志（sha256 `2309ee80841339bc…`） | `kat/sign-05/sm4th_em_d2_128s_tight.log` |
| `sm4th_em_d2_128s_tight` | 密钥生成计时 | `records/sign-05/sm4th_em_d2_128s_tight__keygen.json` |
| `sm4th_em_d2_128s_tight` | 签名计时 | `records/sign-05/sm4th_em_d2_128s_tight__sign.json` |
| `sm4th_em_d2_128s_tight` | 验签计时 | `records/sign-05/sm4th_em_d2_128s_tight__verify.json` |
| `sm4th_em_d2_128s_tight` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_tight__keygen.json` |
| `sm4th_em_d2_128s_tight` | 签名哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_tight__sign.json` |
| `sm4th_em_d2_128s_tight` | 验签哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_tight__verify.json` |
| `ublockith_d3_256f` | KAT 日志（sha256 `b015d7619af5ecd1…`） | `kat/sign-05/ublockith_d3_256f.log` |
| `ublockith_d3_256f` | 密钥生成计时 | `records/sign-05/ublockith_d3_256f__keygen.json` |
| `ublockith_d3_256f` | 签名计时 | `records/sign-05/ublockith_d3_256f__sign.json` |
| `ublockith_d3_256f` | 验签计时 | `records/sign-05/ublockith_d3_256f__verify.json` |
| `ublockith_d3_256f` | 密钥生成哈希剖析 | `profile/sign-05/ublockith_d3_256f__keygen.json` |
| `ublockith_d3_256f` | 签名哈希剖析 | `profile/sign-05/ublockith_d3_256f__sign.json` |
| `ublockith_d3_256f` | 验签哈希剖析 | `profile/sign-05/ublockith_d3_256f__verify.json` |
| `ublockith_d3_256s` | KAT 日志（sha256 `713d1fb479949e44…`） | `kat/sign-05/ublockith_d3_256s.log` |
| `ublockith_d3_256s` | 密钥生成计时 | `records/sign-05/ublockith_d3_256s__keygen.json` |
| `ublockith_d3_256s` | 签名计时 | `records/sign-05/ublockith_d3_256s__sign.json` |
| `ublockith_d3_256s` | 验签计时 | `records/sign-05/ublockith_d3_256s__verify.json` |
| `ublockith_d3_256s` | 密钥生成哈希剖析 | `profile/sign-05/ublockith_d3_256s__keygen.json` |
| `ublockith_d3_256s` | 签名哈希剖析 | `profile/sign-05/ublockith_d3_256s__sign.json` |
| `ublockith_d3_256s` | 验签哈希剖析 | `profile/sign-05/ublockith_d3_256s__verify.json` |
| `ublockith_em_d3_256f` | KAT 日志（sha256 `e7a29a1923c771e9…`） | `kat/sign-05/ublockith_em_d3_256f.log` |
| `ublockith_em_d3_256f` | 密钥生成计时 | `records/sign-05/ublockith_em_d3_256f__keygen.json` |
| `ublockith_em_d3_256f` | 签名计时 | `records/sign-05/ublockith_em_d3_256f__sign.json` |
| `ublockith_em_d3_256f` | 验签计时 | `records/sign-05/ublockith_em_d3_256f__verify.json` |
| `ublockith_em_d3_256f` | 密钥生成哈希剖析 | `profile/sign-05/ublockith_em_d3_256f__keygen.json` |
| `ublockith_em_d3_256f` | 签名哈希剖析 | `profile/sign-05/ublockith_em_d3_256f__sign.json` |
| `ublockith_em_d3_256f` | 验签哈希剖析 | `profile/sign-05/ublockith_em_d3_256f__verify.json` |
| `ublockith_em_d3_256s` | KAT 日志（sha256 `d6d975dc024f571c…`） | `kat/sign-05/ublockith_em_d3_256s.log` |
| `ublockith_em_d3_256s` | 密钥生成计时 | `records/sign-05/ublockith_em_d3_256s__keygen.json` |
| `ublockith_em_d3_256s` | 签名计时 | `records/sign-05/ublockith_em_d3_256s__sign.json` |
| `ublockith_em_d3_256s` | 验签计时 | `records/sign-05/ublockith_em_d3_256s__verify.json` |
| `ublockith_em_d3_256s` | 密钥生成哈希剖析 | `profile/sign-05/ublockith_em_d3_256s__keygen.json` |
| `ublockith_em_d3_256s` | 签名哈希剖析 | `profile/sign-05/ublockith_em_d3_256s__sign.json` |
| `ublockith_em_d3_256s` | 验签哈希剖析 | `profile/sign-05/ublockith_em_d3_256s__verify.json` |
| `vistrutith_d3_512f` | KAT 日志（sha256 `de28b2c9a10e3522…`） | `kat/sign-05/vistrutith_d3_512f.log` |
| `vistrutith_d3_512f` | 密钥生成计时 | `records/sign-05/vistrutith_d3_512f__keygen.json` |
| `vistrutith_d3_512f` | 签名计时 | `records/sign-05/vistrutith_d3_512f__sign.json` |
| `vistrutith_d3_512f` | 验签计时 | `records/sign-05/vistrutith_d3_512f__verify.json` |
| `vistrutith_d3_512f` | 密钥生成哈希剖析 | `profile/sign-05/vistrutith_d3_512f__keygen.json` |
| `vistrutith_d3_512f` | 签名哈希剖析 | `profile/sign-05/vistrutith_d3_512f__sign.json` |
| `vistrutith_d3_512f` | 验签哈希剖析 | `profile/sign-05/vistrutith_d3_512f__verify.json` |
| `vistrutith_d3_512s` | KAT 日志（sha256 `3862844b15c8123f…`） | `kat/sign-05/vistrutith_d3_512s.log` |
| `vistrutith_d3_512s` | 密钥生成计时 | `records/sign-05/vistrutith_d3_512s__keygen.json` |
| `vistrutith_d3_512s` | 签名计时 | `records/sign-05/vistrutith_d3_512s__sign.json` |
| `vistrutith_d3_512s` | 验签计时 | `records/sign-05/vistrutith_d3_512s__verify.json` |
| `vistrutith_d3_512s` | 密钥生成哈希剖析 | `profile/sign-05/vistrutith_d3_512s__keygen.json` |
| `vistrutith_d3_512s` | 签名哈希剖析 | `profile/sign-05/vistrutith_d3_512s__sign.json` |
| `vistrutith_d3_512s` | 验签哈希剖析 | `profile/sign-05/vistrutith_d3_512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
