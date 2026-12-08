# sign-05 Chinith：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-05` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076774162432.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Chinith
- 测量的实现版本：参考实现
- 参数集：`sm4th_d3_128f_loose`, `sm4th_d3_128f_tight`, `sm4th_d3_128s_loose`, `sm4th_d3_128s_tight`, `sm4th_em_d2_128f_loose`, `sm4th_em_d2_128f_tight`, `sm4th_em_d2_128s_loose`, `sm4th_em_d2_128s_tight`, `ublockith_d3_256f`, `ublockith_d3_256s`, `ublockith_em_d3_256f`, `ublockith_em_d3_256s`, `vistrutith_d3_512f`, `vistrutith_d3_512s`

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
| `sm4th_d3_128f_loose` | 密钥生成 | 12.0 k | 5.72 µs | 1.75e+05 | 5.72 µs | 100000 (5 × 20000) |
| `sm4th_d3_128f_loose` | 签名 | 125.86 M | 60.1 ms | 16.6 | 60.1 ms | 100 (5 × 20) |
| `sm4th_d3_128f_loose` | 验签 | 83.72 M | 40 ms | 25 | 40 ms | 130 (5 × 26) |
| `sm4th_d3_128f_tight` | 密钥生成 | 11.9 k | 5.7 µs | 1.76e+05 | 5.7 µs | 100000 (5 × 20000) |
| `sm4th_d3_128f_tight` | 签名 | 194.81 M | 93.1 ms | 10.7 | 93.1 ms | 100 (5 × 20) |
| `sm4th_d3_128f_tight` | 验签 | 120.51 M | 57.6 ms | 17.4 | 57.6 ms | 100 (5 × 20) |
| `sm4th_d3_128s_loose` | 密钥生成 | 12.0 k | 5.73 µs | 1.74e+05 | 5.72 µs | 100000 (5 × 20000) |
| `sm4th_d3_128s_loose` | 签名 | 354.25 M | 171 ms | 5.86 | 169 ms | 100 (5 × 20) |
| `sm4th_d3_128s_loose` | 验签 | 296.38 M | 143 ms | 6.99 | 141 ms | 100 (5 × 20) |
| `sm4th_d3_128s_tight` | 密钥生成 | 11.9 k | 5.7 µs | 1.75e+05 | 5.7 µs | 100000 (5 × 20000) |
| `sm4th_d3_128s_tight` | 签名 | 422.51 M | 203 ms | 4.93 | 202 ms | 100 (5 × 20) |
| `sm4th_d3_128s_tight` | 验签 | 338.39 M | 162 ms | 6.18 | 162 ms | 100 (5 × 20) |
| `sm4th_em_d2_128f_loose` | 密钥生成 | 11.9 k | 5.7 µs | 1.76e+05 | 5.69 µs | 100000 (5 × 20000) |
| `sm4th_em_d2_128f_loose` | 签名 | 29.92 M | 14.3 ms | 70 | 14.3 ms | 350 (5 × 70) |
| `sm4th_em_d2_128f_loose` | 验签 | 28.37 M | 13.6 ms | 73.8 | 13.6 ms | 370 (5 × 74) |
| `sm4th_em_d2_128f_tight` | 密钥生成 | 11.9 k | 5.71 µs | 1.75e+05 | 5.7 µs | 100000 (5 × 20000) |
| `sm4th_em_d2_128f_tight` | 签名 | 34.15 M | 16.3 ms | 61.3 | 16.3 ms | 310 (5 × 62) |
| `sm4th_em_d2_128f_tight` | 验签 | 32.63 M | 15.6 ms | 64.2 | 15.6 ms | 320 (5 × 64) |
| `sm4th_em_d2_128s_loose` | 密钥生成 | 11.9 k | 5.69 µs | 1.76e+05 | 5.69 µs | 100000 (5 × 20000) |
| `sm4th_em_d2_128s_loose` | 签名 | 196.83 M | 94.1 ms | 10.6 | 94.1 ms | 100 (5 × 20) |
| `sm4th_em_d2_128s_loose` | 验签 | 186.07 M | 88.9 ms | 11.2 | 89 ms | 100 (5 × 20) |
| `sm4th_em_d2_128s_tight` | 密钥生成 | 11.9 k | 5.68 µs | 1.76e+05 | 5.68 µs | 100000 (5 × 20000) |
| `sm4th_em_d2_128s_tight` | 签名 | 232.02 M | 114 ms | 8.8 | 114 ms | 100 (5 × 20) |
| `sm4th_em_d2_128s_tight` | 验签 | 220.22 M | 105 ms | 9.49 | 105 ms | 100 (5 × 20) |
| `ublockith_d3_256f` | 密钥生成 | 14.6 k | 6.99 µs | 1.43e+05 | 7 µs | 100000 (5 × 20000) |
| `ublockith_d3_256f` | 签名 | 351.34 M | 169 ms | 5.9 | 168 ms | 100 (5 × 20) |
| `ublockith_d3_256f` | 验签 | 407.09 M | 196 ms | 5.1 | 195 ms | 100 (5 × 20) |
| `ublockith_d3_256s` | 密钥生成 | 14.6 k | 6.99 µs | 1.43e+05 | 6.99 µs | 100000 (5 × 20000) |
| `ublockith_d3_256s` | 签名 | 1.08 G | 521 ms | 1.92 | 521 ms | 100 (5 × 20) |
| `ublockith_d3_256s` | 验签 | 1.14 G | 544 ms | 1.84 | 544 ms | 100 (5 × 20) |
| `ublockith_em_d3_256f` | 密钥生成 | 14.7 k | 7.01 µs | 1.43e+05 | 7.01 µs | 100000 (5 × 20000) |
| `ublockith_em_d3_256f` | 签名 | 267.51 M | 128 ms | 7.79 | 128 ms | 100 (5 × 20) |
| `ublockith_em_d3_256f` | 验签 | 310.14 M | 150 ms | 6.69 | 148 ms | 100 (5 × 20) |
| `ublockith_em_d3_256s` | 密钥生成 | 14.7 k | 7.01 µs | 1.43e+05 | 7 µs | 100000 (5 × 20000) |
| `ublockith_em_d3_256s` | 签名 | 897.43 M | 436 ms | 2.3 | 434 ms | 100 (5 × 20) |
| `ublockith_em_d3_256s` | 验签 | 923.48 M | 442 ms | 2.26 | 442 ms | 100 (5 × 20) |
| `vistrutith_d3_512f` | 密钥生成 | 15.9 k | 7.6 µs | 1.32e+05 | 7.61 µs | 100000 (5 × 20000) |
| `vistrutith_d3_512f` | 签名 | 6.37 G | 3.05 s | 0.328 | 3.05 s | 100 (5 × 20) |
| `vistrutith_d3_512f` | 验签 | 5.27 G | 2.52 s | 0.396 | 2.52 s | 100 (5 × 20) |
| `vistrutith_d3_512s` | 密钥生成 | 15.9 k | 7.59 µs | 1.32e+05 | 7.6 µs | 100000 (5 × 20000) |
| `vistrutith_d3_512s` | 签名 | 11.79 G | 5.67 s | 0.176 | 5.67 s | 100 (5 × 20) |
| `vistrutith_d3_512s` | 验签 | 10.70 G | 5.12 s | 0.195 | 5.12 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `sm4th_d3_128f_loose` | 密钥生成 | 143905 | 1756 KiB | 1836 KiB |
| `sm4th_d3_128f_loose` | 签名 | 143905 | 1772 KiB | 3316 KiB |
| `sm4th_d3_128f_loose` | 验签 | 143905 | 2264 KiB | 3260 KiB |
| `sm4th_d3_128f_tight` | 密钥生成 | 184837 | 1788 KiB | 1868 KiB |
| `sm4th_d3_128f_tight` | 签名 | 184837 | 1808 KiB | 3908 KiB |
| `sm4th_d3_128f_tight` | 验签 | 184837 | 2372 KiB | 4764 KiB |
| `sm4th_d3_128s_loose` | 密钥生成 | 143905 | 1764 KiB | 1844 KiB |
| `sm4th_d3_128s_loose` | 签名 | 143905 | 1784 KiB | 10600 KiB |
| `sm4th_d3_128s_loose` | 验签 | 143905 | 2460 KiB | 16500 KiB |
| `sm4th_d3_128s_tight` | 密钥生成 | 184837 | 1792 KiB | 1892 KiB |
| `sm4th_d3_128s_tight` | 签名 | 184837 | 1800 KiB | 15748 KiB |
| `sm4th_d3_128s_tight` | 验签 | 184837 | 2972 KiB | 15820 KiB |
| `sm4th_em_d2_128f_loose` | 密钥生成 | 104225 | 1768 KiB | 1852 KiB |
| `sm4th_em_d2_128f_loose` | 签名 | 104225 | 1768 KiB | 2780 KiB |
| `sm4th_em_d2_128f_loose` | 验签 | 104225 | 2172 KiB | 2772 KiB |
| `sm4th_em_d2_128f_tight` | 密钥生成 | 131853 | 1804 KiB | 1868 KiB |
| `sm4th_em_d2_128f_tight` | 签名 | 131853 | 1788 KiB | 3212 KiB |
| `sm4th_em_d2_128f_tight` | 验签 | 131853 | 2120 KiB | 3268 KiB |
| `sm4th_em_d2_128s_loose` | 密钥生成 | 104225 | 1744 KiB | 1848 KiB |
| `sm4th_em_d2_128s_loose` | 签名 | 104225 | 1764 KiB | 7800 KiB |
| `sm4th_em_d2_128s_loose` | 验签 | 104225 | 2152 KiB | 7848 KiB |
| `sm4th_em_d2_128s_tight` | 密钥生成 | 131853 | 1800 KiB | 1892 KiB |
| `sm4th_em_d2_128s_tight` | 签名 | 131853 | 1788 KiB | 12036 KiB |
| `sm4th_em_d2_128s_tight` | 验签 | 131853 | 2408 KiB | 12200 KiB |
| `ublockith_d3_256f` | 密钥生成 | 150513 | 1792 KiB | 1920 KiB |
| `ublockith_d3_256f` | 签名 | 150513 | 1848 KiB | 9284 KiB |
| `ublockith_d3_256f` | 验签 | 150513 | 2520 KiB | 13296 KiB |
| `ublockith_d3_256s` | 密钥生成 | 145913 | 1784 KiB | 1908 KiB |
| `ublockith_d3_256s` | 签名 | 145913 | 1748 KiB | 17148 KiB |
| `ublockith_d3_256s` | 验签 | 145913 | 6872 KiB | 17136 KiB |
| `ublockith_em_d3_256f` | 密钥生成 | 149537 | 1752 KiB | 1936 KiB |
| `ublockith_em_d3_256f` | 签名 | 149537 | 1836 KiB | 4232 KiB |
| `ublockith_em_d3_256f` | 验签 | 149537 | 2656 KiB | 3980 KiB |
| `ublockith_em_d3_256s` | 密钥生成 | 149537 | 1772 KiB | 1900 KiB |
| `ublockith_em_d3_256s` | 签名 | 149537 | 1816 KiB | 16380 KiB |
| `ublockith_em_d3_256s` | 验签 | 149537 | 6328 KiB | 17792 KiB |
| `vistrutith_d3_512f` | 密钥生成 | 191201 | 1908 KiB | 1992 KiB |
| `vistrutith_d3_512f` | 签名 | 191201 | 1920 KiB | 9332 KiB |
| `vistrutith_d3_512f` | 验签 | 191201 | 3556 KiB | 9104 KiB |
| `vistrutith_d3_512s` | 密钥生成 | 191201 | 1876 KiB | 1948 KiB |
| `vistrutith_d3_512s` | 签名 | 191201 | 1896 KiB | 55724 KiB |
| `vistrutith_d3_512s` | 验签 | 191201 | 11692 KiB | 63592 KiB |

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
| `sm4th_d3_128f_loose` | 签名 | 2.7% | 0.0% | drng 1, pseudoXOF 2, sm3hash 352 |
| `sm4th_d3_128f_loose` | 验签 | 3.0% | 0.0% | pseudoXOF 2, sm3hash 20 |
| `sm4th_d3_128f_tight` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_d3_128f_tight` | 签名 | 5.9% | 0.0% | drng 1, pseudoXOF 2, pseudohash 23, sm3hash 529 |
| `sm4th_d3_128f_tight` | 验签 | 8.3% | 0.0% | pseudoXOF 2, pseudohash 22, sm3hash 3 |
| `sm4th_d3_128s_loose` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_d3_128s_loose` | 签名 | 11% | 0.0% | drng 1, pseudoXOF 2, sm3hash 7.98e+03 |
| `sm4th_d3_128s_loose` | 验签 | 5.3% | 0.0% | pseudoXOF 2, sm3hash 15 |
| `sm4th_d3_128s_tight` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_d3_128s_tight` | 签名 | 21% | 0.0% | drng 1, pseudoXOF 2, pseudohash 16, sm3hash 4.43e+03 |
| `sm4th_d3_128s_tight` | 验签 | 22% | 0.0% | pseudoXOF 2, pseudohash 15, sm3hash 3 |
| `sm4th_em_d2_128f_loose` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_em_d2_128f_loose` | 签名 | 11% | 0.0% | drng 1, pseudoXOF 303, sm3hash 19 |
| `sm4th_em_d2_128f_loose` | 验签 | 8.4% | 0.0% | pseudoXOF 4, sm3hash 18 |
| `sm4th_em_d2_128f_tight` | 密钥生成 | 0.0% | 89% | drng 2.34 |
| `sm4th_em_d2_128f_tight` | 签名 | 31% | 0.0% | drng 1, pseudoXOF 256, pseudohash 23, sm3hash 2 |
| `sm4th_em_d2_128f_tight` | 验签 | 30% | 0.0% | pseudoXOF 3, pseudohash 22, sm3hash 2 |
| `sm4th_em_d2_128s_loose` | 密钥生成 | 0.0% | 89% | drng 2.34 |
| `sm4th_em_d2_128s_loose` | 签名 | 14% | 0.0% | drng 1, pseudoXOF 4.26e+03, sm3hash 14 |
| `sm4th_em_d2_128s_loose` | 验签 | 8.3% | 0.0% | pseudoXOF 4, sm3hash 13 |
| `sm4th_em_d2_128s_tight` | 密钥生成 | 0.0% | 88% | drng 2.34 |
| `sm4th_em_d2_128s_tight` | 签名 | 36% | 0.0% | drng 1, pseudoXOF 2.95e+03, pseudohash 16, sm3hash 2 |
| `sm4th_em_d2_128s_tight` | 验签 | 34% | 0.0% | pseudoXOF 3, pseudohash 15, sm3hash 2 |
| `ublockith_d3_256f` | 密钥生成 | 0.0% | 72% | drng 2.34 |
| `ublockith_d3_256f` | 签名 | 6.7% | 0.0% | drng 1, pseudoXOF 2, pseudohash 35, sm3hash 109 |
| `ublockith_d3_256f` | 验签 | 5.7% | 0.0% | pseudoXOF 2, pseudohash 34, sm3hash 2 |
| `ublockith_d3_256s` | 密钥生成 | 0.0% | 72% | drng 2.34 |
| `ublockith_d3_256s` | 签名 | 16% | 0.0% | drng 1, pseudoXOF 2, pseudohash 25, sm3hash 50.3 |
| `ublockith_d3_256s` | 验签 | 15% | 0.0% | pseudoXOF 2, pseudohash 24, sm3hash 2 |
| `ublockith_em_d3_256f` | 密钥生成 | 0.0% | 72% | drng 2.34 |
| `ublockith_em_d3_256f` | 签名 | 8.8% | 0.0% | drng 1, pseudoXOF 2, pseudohash 35, sm3hash 251 |
| `ublockith_em_d3_256f` | 验签 | 7.2% | 0.0% | pseudoXOF 2, pseudohash 34, sm3hash 2 |
| `ublockith_em_d3_256s` | 密钥生成 | 0.0% | 72% | drng 2.34 |
| `ublockith_em_d3_256s` | 签名 | 21% | 0.0% | drng 1, pseudoXOF 2, pseudohash 25, sm3hash 3.75e+03 |
| `ublockith_em_d3_256s` | 验签 | 18% | 0.0% | pseudoXOF 2, pseudohash 24, sm3hash 2 |
| `vistrutith_d3_512f` | 密钥生成 | 0.0% | 87% | drng 2.34 |
| `vistrutith_d3_512f` | 签名 | 1.7% | 0.0% | drng 1, pseudoXOF 2, pseudohash 123, sm3hash 1 |
| `vistrutith_d3_512f` | 验签 | 2.0% | 0.0% | pseudoXOF 2, pseudohash 67, sm3hash 1 |
| `vistrutith_d3_512s` | 密钥生成 | 0.0% | 87% | drng 2.34 |
| `vistrutith_d3_512s` | 签名 | 6.6% | 0.0% | drng 1, pseudoXOF 2, pseudohash 69.7, sm3hash 1 |
| `vistrutith_d3_512s` | 验签 | 7.2% | 0.0% | pseudoXOF 2, pseudohash 47, sm3hash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `sm4th_d3_128f_loose` | KAT 日志（sha256 `6bc8eaf9d5f2fa41…`） | `kat/sign-05/sm4th_d3_128f_loose.log` |
| `sm4th_d3_128f_loose` | 密钥生成计时 | `records/sign-05/sm4th_d3_128f_loose__keygen.json` |
| `sm4th_d3_128f_loose` | 签名计时 | `records/sign-05/sm4th_d3_128f_loose__sign.json` |
| `sm4th_d3_128f_loose` | 验签计时 | `records/sign-05/sm4th_d3_128f_loose__verify.json` |
| `sm4th_d3_128f_loose` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_d3_128f_loose__keygen.json` |
| `sm4th_d3_128f_loose` | 签名哈希剖析 | `profile/sign-05/sm4th_d3_128f_loose__sign.json` |
| `sm4th_d3_128f_loose` | 验签哈希剖析 | `profile/sign-05/sm4th_d3_128f_loose__verify.json` |
| `sm4th_d3_128f_tight` | KAT 日志（sha256 `d13a1f2ba0dedb3a…`） | `kat/sign-05/sm4th_d3_128f_tight.log` |
| `sm4th_d3_128f_tight` | 密钥生成计时 | `records/sign-05/sm4th_d3_128f_tight__keygen.json` |
| `sm4th_d3_128f_tight` | 签名计时 | `records/sign-05/sm4th_d3_128f_tight__sign.json` |
| `sm4th_d3_128f_tight` | 验签计时 | `records/sign-05/sm4th_d3_128f_tight__verify.json` |
| `sm4th_d3_128f_tight` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_d3_128f_tight__keygen.json` |
| `sm4th_d3_128f_tight` | 签名哈希剖析 | `profile/sign-05/sm4th_d3_128f_tight__sign.json` |
| `sm4th_d3_128f_tight` | 验签哈希剖析 | `profile/sign-05/sm4th_d3_128f_tight__verify.json` |
| `sm4th_d3_128s_loose` | KAT 日志（sha256 `d1b8bbe31ff1e6a3…`） | `kat/sign-05/sm4th_d3_128s_loose.log` |
| `sm4th_d3_128s_loose` | 密钥生成计时 | `records/sign-05/sm4th_d3_128s_loose__keygen.json` |
| `sm4th_d3_128s_loose` | 签名计时 | `records/sign-05/sm4th_d3_128s_loose__sign.json` |
| `sm4th_d3_128s_loose` | 验签计时 | `records/sign-05/sm4th_d3_128s_loose__verify.json` |
| `sm4th_d3_128s_loose` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_d3_128s_loose__keygen.json` |
| `sm4th_d3_128s_loose` | 签名哈希剖析 | `profile/sign-05/sm4th_d3_128s_loose__sign.json` |
| `sm4th_d3_128s_loose` | 验签哈希剖析 | `profile/sign-05/sm4th_d3_128s_loose__verify.json` |
| `sm4th_d3_128s_tight` | KAT 日志（sha256 `2be015f8463d0b1d…`） | `kat/sign-05/sm4th_d3_128s_tight.log` |
| `sm4th_d3_128s_tight` | 密钥生成计时 | `records/sign-05/sm4th_d3_128s_tight__keygen.json` |
| `sm4th_d3_128s_tight` | 签名计时 | `records/sign-05/sm4th_d3_128s_tight__sign.json` |
| `sm4th_d3_128s_tight` | 验签计时 | `records/sign-05/sm4th_d3_128s_tight__verify.json` |
| `sm4th_d3_128s_tight` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_d3_128s_tight__keygen.json` |
| `sm4th_d3_128s_tight` | 签名哈希剖析 | `profile/sign-05/sm4th_d3_128s_tight__sign.json` |
| `sm4th_d3_128s_tight` | 验签哈希剖析 | `profile/sign-05/sm4th_d3_128s_tight__verify.json` |
| `sm4th_em_d2_128f_loose` | KAT 日志（sha256 `02be1ed91a125359…`） | `kat/sign-05/sm4th_em_d2_128f_loose.log` |
| `sm4th_em_d2_128f_loose` | 密钥生成计时 | `records/sign-05/sm4th_em_d2_128f_loose__keygen.json` |
| `sm4th_em_d2_128f_loose` | 签名计时 | `records/sign-05/sm4th_em_d2_128f_loose__sign.json` |
| `sm4th_em_d2_128f_loose` | 验签计时 | `records/sign-05/sm4th_em_d2_128f_loose__verify.json` |
| `sm4th_em_d2_128f_loose` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_loose__keygen.json` |
| `sm4th_em_d2_128f_loose` | 签名哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_loose__sign.json` |
| `sm4th_em_d2_128f_loose` | 验签哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_loose__verify.json` |
| `sm4th_em_d2_128f_tight` | KAT 日志（sha256 `af19563528946915…`） | `kat/sign-05/sm4th_em_d2_128f_tight.log` |
| `sm4th_em_d2_128f_tight` | 密钥生成计时 | `records/sign-05/sm4th_em_d2_128f_tight__keygen.json` |
| `sm4th_em_d2_128f_tight` | 签名计时 | `records/sign-05/sm4th_em_d2_128f_tight__sign.json` |
| `sm4th_em_d2_128f_tight` | 验签计时 | `records/sign-05/sm4th_em_d2_128f_tight__verify.json` |
| `sm4th_em_d2_128f_tight` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_tight__keygen.json` |
| `sm4th_em_d2_128f_tight` | 签名哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_tight__sign.json` |
| `sm4th_em_d2_128f_tight` | 验签哈希剖析 | `profile/sign-05/sm4th_em_d2_128f_tight__verify.json` |
| `sm4th_em_d2_128s_loose` | KAT 日志（sha256 `dc60df899d079f90…`） | `kat/sign-05/sm4th_em_d2_128s_loose.log` |
| `sm4th_em_d2_128s_loose` | 密钥生成计时 | `records/sign-05/sm4th_em_d2_128s_loose__keygen.json` |
| `sm4th_em_d2_128s_loose` | 签名计时 | `records/sign-05/sm4th_em_d2_128s_loose__sign.json` |
| `sm4th_em_d2_128s_loose` | 验签计时 | `records/sign-05/sm4th_em_d2_128s_loose__verify.json` |
| `sm4th_em_d2_128s_loose` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_loose__keygen.json` |
| `sm4th_em_d2_128s_loose` | 签名哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_loose__sign.json` |
| `sm4th_em_d2_128s_loose` | 验签哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_loose__verify.json` |
| `sm4th_em_d2_128s_tight` | KAT 日志（sha256 `828383a77f982618…`） | `kat/sign-05/sm4th_em_d2_128s_tight.log` |
| `sm4th_em_d2_128s_tight` | 密钥生成计时 | `records/sign-05/sm4th_em_d2_128s_tight__keygen.json` |
| `sm4th_em_d2_128s_tight` | 签名计时 | `records/sign-05/sm4th_em_d2_128s_tight__sign.json` |
| `sm4th_em_d2_128s_tight` | 验签计时 | `records/sign-05/sm4th_em_d2_128s_tight__verify.json` |
| `sm4th_em_d2_128s_tight` | 密钥生成哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_tight__keygen.json` |
| `sm4th_em_d2_128s_tight` | 签名哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_tight__sign.json` |
| `sm4th_em_d2_128s_tight` | 验签哈希剖析 | `profile/sign-05/sm4th_em_d2_128s_tight__verify.json` |
| `ublockith_d3_256f` | KAT 日志（sha256 `4e4cbfb8202155f3…`） | `kat/sign-05/ublockith_d3_256f.log` |
| `ublockith_d3_256f` | 密钥生成计时 | `records/sign-05/ublockith_d3_256f__keygen.json` |
| `ublockith_d3_256f` | 签名计时 | `records/sign-05/ublockith_d3_256f__sign.json` |
| `ublockith_d3_256f` | 验签计时 | `records/sign-05/ublockith_d3_256f__verify.json` |
| `ublockith_d3_256f` | 密钥生成哈希剖析 | `profile/sign-05/ublockith_d3_256f__keygen.json` |
| `ublockith_d3_256f` | 签名哈希剖析 | `profile/sign-05/ublockith_d3_256f__sign.json` |
| `ublockith_d3_256f` | 验签哈希剖析 | `profile/sign-05/ublockith_d3_256f__verify.json` |
| `ublockith_d3_256s` | KAT 日志（sha256 `cc48efc0b26a0cac…`） | `kat/sign-05/ublockith_d3_256s.log` |
| `ublockith_d3_256s` | 密钥生成计时 | `records/sign-05/ublockith_d3_256s__keygen.json` |
| `ublockith_d3_256s` | 签名计时 | `records/sign-05/ublockith_d3_256s__sign.json` |
| `ublockith_d3_256s` | 验签计时 | `records/sign-05/ublockith_d3_256s__verify.json` |
| `ublockith_d3_256s` | 密钥生成哈希剖析 | `profile/sign-05/ublockith_d3_256s__keygen.json` |
| `ublockith_d3_256s` | 签名哈希剖析 | `profile/sign-05/ublockith_d3_256s__sign.json` |
| `ublockith_d3_256s` | 验签哈希剖析 | `profile/sign-05/ublockith_d3_256s__verify.json` |
| `ublockith_em_d3_256f` | KAT 日志（sha256 `f36ddf98437a22cb…`） | `kat/sign-05/ublockith_em_d3_256f.log` |
| `ublockith_em_d3_256f` | 密钥生成计时 | `records/sign-05/ublockith_em_d3_256f__keygen.json` |
| `ublockith_em_d3_256f` | 签名计时 | `records/sign-05/ublockith_em_d3_256f__sign.json` |
| `ublockith_em_d3_256f` | 验签计时 | `records/sign-05/ublockith_em_d3_256f__verify.json` |
| `ublockith_em_d3_256f` | 密钥生成哈希剖析 | `profile/sign-05/ublockith_em_d3_256f__keygen.json` |
| `ublockith_em_d3_256f` | 签名哈希剖析 | `profile/sign-05/ublockith_em_d3_256f__sign.json` |
| `ublockith_em_d3_256f` | 验签哈希剖析 | `profile/sign-05/ublockith_em_d3_256f__verify.json` |
| `ublockith_em_d3_256s` | KAT 日志（sha256 `b89809c29b12b12b…`） | `kat/sign-05/ublockith_em_d3_256s.log` |
| `ublockith_em_d3_256s` | 密钥生成计时 | `records/sign-05/ublockith_em_d3_256s__keygen.json` |
| `ublockith_em_d3_256s` | 签名计时 | `records/sign-05/ublockith_em_d3_256s__sign.json` |
| `ublockith_em_d3_256s` | 验签计时 | `records/sign-05/ublockith_em_d3_256s__verify.json` |
| `ublockith_em_d3_256s` | 密钥生成哈希剖析 | `profile/sign-05/ublockith_em_d3_256s__keygen.json` |
| `ublockith_em_d3_256s` | 签名哈希剖析 | `profile/sign-05/ublockith_em_d3_256s__sign.json` |
| `ublockith_em_d3_256s` | 验签哈希剖析 | `profile/sign-05/ublockith_em_d3_256s__verify.json` |
| `vistrutith_d3_512f` | KAT 日志（sha256 `5f12dc08029b13e8…`） | `kat/sign-05/vistrutith_d3_512f.log` |
| `vistrutith_d3_512f` | 密钥生成计时 | `records/sign-05/vistrutith_d3_512f__keygen.json` |
| `vistrutith_d3_512f` | 签名计时 | `records/sign-05/vistrutith_d3_512f__sign.json` |
| `vistrutith_d3_512f` | 验签计时 | `records/sign-05/vistrutith_d3_512f__verify.json` |
| `vistrutith_d3_512f` | 密钥生成哈希剖析 | `profile/sign-05/vistrutith_d3_512f__keygen.json` |
| `vistrutith_d3_512f` | 签名哈希剖析 | `profile/sign-05/vistrutith_d3_512f__sign.json` |
| `vistrutith_d3_512f` | 验签哈希剖析 | `profile/sign-05/vistrutith_d3_512f__verify.json` |
| `vistrutith_d3_512s` | KAT 日志（sha256 `a108d377c300aec2…`） | `kat/sign-05/vistrutith_d3_512s.log` |
| `vistrutith_d3_512s` | 密钥生成计时 | `records/sign-05/vistrutith_d3_512s__keygen.json` |
| `vistrutith_d3_512s` | 签名计时 | `records/sign-05/vistrutith_d3_512s__sign.json` |
| `vistrutith_d3_512s` | 验签计时 | `records/sign-05/vistrutith_d3_512s__verify.json` |
| `vistrutith_d3_512s` | 密钥生成哈希剖析 | `profile/sign-05/vistrutith_d3_512s__keygen.json` |
| `vistrutith_d3_512s` | 签名哈希剖析 | `profile/sign-05/vistrutith_d3_512s__sign.json` |
| `vistrutith_d3_512s` | 验签哈希剖析 | `profile/sign-05/vistrutith_d3_512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
