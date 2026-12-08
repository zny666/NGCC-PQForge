# sign-19 Phoenix：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-19` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561087113121792.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Phoenix
- 测量的实现版本：参考实现
- 参数集：`Phoenix-SHAKE-128f`, `Phoenix-SHAKE-128s`, `Phoenix-SHAKE-192f`, `Phoenix-SHAKE-192s`, `Phoenix-SHAKE-256f`, `Phoenix-SHAKE-256s`, `Phoenix-SHAKE-384f`, `Phoenix-SHAKE-384s`, `Phoenix-SHAKE-512f`, `Phoenix-SHAKE-512s`, `Phoenix-SM3-128f`, `Phoenix-SM3-128s`, `Phoenix-SM3-192f`, `Phoenix-SM3-192s`, `Phoenix-SM3-256f`, `Phoenix-SM3-256s`, `Phoenix-SM3-384f`, `Phoenix-SM3-384s`, `Phoenix-SM3-512f`, `Phoenix-SM3-512s`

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
| `Phoenix-SHAKE-128f` | 密钥生成 | 9.77 M | 4.7 ms | 213 | 4.7 ms | 995 (5 × 199) |
| `Phoenix-SHAKE-128f` | 签名 | 186.43 M | 89.6 ms | 11.2 | 89.7 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-128f` | 验签 | 4.99 M | 2.38 ms | 419 | 2.38 ms | 2050 (5 × 410) |
| `Phoenix-SHAKE-128s` | 密钥生成 | 307.13 M | 147 ms | 6.81 | 147 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-128s` | 签名 | 3.27 G | 1.57 s | 0.637 | 1.57 s | 100 (5 × 20) |
| `Phoenix-SHAKE-128s` | 验签 | 12.11 M | 5.78 ms | 173 | 5.79 ms | 855 (5 × 171) |
| `Phoenix-SHAKE-192f` | 密钥生成 | 14.64 M | 7.03 ms | 142 | 7.02 ms | 735 (5 × 147) |
| `Phoenix-SHAKE-192f` | 签名 | 290.69 M | 139 ms | 7.17 | 139 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-192f` | 验签 | 7.53 M | 3.6 ms | 278 | 3.6 ms | 1375 (5 × 275) |
| `Phoenix-SHAKE-192s` | 密钥生成 | 538.45 M | 257 ms | 3.89 | 257 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-192s` | 签名 | 5.59 G | 2.68 s | 0.373 | 2.68 s | 100 (5 × 20) |
| `Phoenix-SHAKE-192s` | 验签 | 19.20 M | 9.17 ms | 109 | 9.18 ms | 535 (5 × 107) |
| `Phoenix-SHAKE-256f` | 密钥生成 | 29.75 M | 14.2 ms | 70.2 | 14.2 ms | 345 (5 × 69) |
| `Phoenix-SHAKE-256f` | 签名 | 576.55 M | 276 ms | 3.62 | 276 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-256f` | 验签 | 14.99 M | 7.16 ms | 140 | 7.15 ms | 695 (5 × 139) |
| `Phoenix-SHAKE-256s` | 密钥生成 | 387.92 M | 185 ms | 5.4 | 185 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-256s` | 签名 | 5.15 G | 2.47 s | 0.405 | 2.47 s | 100 (5 × 20) |
| `Phoenix-SHAKE-256s` | 验签 | 33.58 M | 16 ms | 62.3 | 16 ms | 310 (5 × 62) |
| `Phoenix-SHAKE-384f` | 密钥生成 | 65.91 M | 31.5 ms | 31.7 | 31.5 ms | 160 (5 × 32) |
| `Phoenix-SHAKE-384f` | 签名 | 2.05 G | 983 ms | 1.02 | 985 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-384f` | 验签 | 36.17 M | 17.3 ms | 57.9 | 17.3 ms | 295 (5 × 59) |
| `Phoenix-SHAKE-384s` | 密钥生成 | 651.57 M | 313 ms | 3.2 | 311 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-384s` | 签名 | 9.03 G | 4.33 s | 0.231 | 4.33 s | 100 (5 × 20) |
| `Phoenix-SHAKE-384s` | 验签 | 57.15 M | 27.6 ms | 36.2 | 27.6 ms | 185 (5 × 37) |
| `Phoenix-SHAKE-512f` | 密钥生成 | 231.73 M | 111 ms | 9.03 | 111 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-512f` | 签名 | 5.34 G | 2.56 s | 0.391 | 2.56 s | 100 (5 × 20) |
| `Phoenix-SHAKE-512f` | 验签 | 123.82 M | 59.7 ms | 16.7 | 59.7 ms | 100 (5 × 20) |
| `Phoenix-SHAKE-512s` | 密钥生成 | 2.41 G | 1.16 s | 0.864 | 1.16 s | 100 (5 × 20) |
| `Phoenix-SHAKE-512s` | 签名 | 22.26 G | 10.7 s | 0.0936 | 10.7 s | 80 (5 × 16) |
| `Phoenix-SHAKE-512s` | 验签 | 39.06 M | 18.8 ms | 53.2 | 18.8 ms | 265 (5 × 53) |
| `Phoenix-SM3-128f` | 密钥生成 | 10.80 M | 5.16 ms | 194 | 5.16 ms | 970 (5 × 194) |
| `Phoenix-SM3-128f` | 签名 | 219.91 M | 105 ms | 9.52 | 105 ms | 100 (5 × 20) |
| `Phoenix-SM3-128f` | 验签 | 6.08 M | 2.9 ms | 345 | 2.9 ms | 1715 (5 × 343) |
| `Phoenix-SM3-128s` | 密钥生成 | 343.22 M | 164 ms | 6.1 | 164 ms | 100 (5 × 20) |
| `Phoenix-SM3-128s` | 签名 | 3.90 G | 1.87 s | 0.534 | 1.87 s | 100 (5 × 20) |
| `Phoenix-SM3-128s` | 验签 | 13.88 M | 6.63 ms | 151 | 6.63 ms | 755 (5 × 151) |
| `Phoenix-SM3-192f` | 密钥生成 | 29.84 M | 14.3 ms | 70.2 | 14.3 ms | 350 (5 × 70) |
| `Phoenix-SM3-192f` | 签名 | 587.62 M | 282 ms | 3.55 | 281 ms | 100 (5 × 20) |
| `Phoenix-SM3-192f` | 验签 | 15.70 M | 7.5 ms | 133 | 7.5 ms | 670 (5 × 134) |
| `Phoenix-SM3-192s` | 密钥生成 | 1.11 G | 534 ms | 1.87 | 533 ms | 100 (5 × 20) |
| `Phoenix-SM3-192s` | 签名 | 11.52 G | 5.53 s | 0.181 | 5.53 s | 100 (5 × 20) |
| `Phoenix-SM3-192s` | 验签 | 39.76 M | 19 ms | 52.7 | 19 ms | 265 (5 × 53) |
| `Phoenix-SM3-256f` | 密钥生成 | 59.14 M | 28.2 ms | 35.4 | 28.3 ms | 180 (5 × 36) |
| `Phoenix-SM3-256f` | 签名 | 1.12 G | 538 ms | 1.86 | 538 ms | 100 (5 × 20) |
| `Phoenix-SM3-256f` | 验签 | 30.04 M | 14.4 ms | 69.7 | 14.3 ms | 350 (5 × 70) |
| `Phoenix-SM3-256s` | 密钥生成 | 777.96 M | 373 ms | 2.68 | 372 ms | 100 (5 × 20) |
| `Phoenix-SM3-256s` | 签名 | 10.54 G | 5.05 s | 0.198 | 5.05 s | 100 (5 × 20) |
| `Phoenix-SM3-256s` | 验签 | 67.56 M | 32.3 ms | 31 | 32.3 ms | 155 (5 × 31) |
| `Phoenix-SM3-384f` | 密钥生成 | 124.61 M | 59.5 ms | 16.8 | 59.6 ms | 100 (5 × 20) |
| `Phoenix-SM3-384f` | 签名 | 3.55 G | 1.7 s | 0.587 | 1.7 s | 100 (5 × 20) |
| `Phoenix-SM3-384f` | 验签 | 67.63 M | 32.3 ms | 31 | 32.3 ms | 155 (5 × 31) |
| `Phoenix-SM3-384s` | 密钥生成 | 1.22 G | 583 ms | 1.72 | 583 ms | 100 (5 × 20) |
| `Phoenix-SM3-384s` | 签名 | 16.64 G | 7.98 s | 0.125 | 7.98 s | 100 (5 × 20) |
| `Phoenix-SM3-384s` | 验签 | 106.66 M | 50.9 ms | 19.6 | 51 ms | 100 (5 × 20) |
| `Phoenix-SM3-512f` | 密钥生成 | 248.00 M | 118 ms | 8.44 | 119 ms | 100 (5 × 20) |
| `Phoenix-SM3-512f` | 签名 | 6.03 G | 2.89 s | 0.346 | 2.89 s | 100 (5 × 20) |
| `Phoenix-SM3-512f` | 验签 | 133.86 M | 63.9 ms | 15.6 | 63.9 ms | 100 (5 × 20) |
| `Phoenix-SM3-512s` | 密钥生成 | 2.58 G | 1.24 s | 0.808 | 1.24 s | 100 (5 × 20) |
| `Phoenix-SM3-512s` | 签名 | 25.75 G | 12.3 s | 0.081 | 12.3 s | 70 (5 × 14) |
| `Phoenix-SM3-512s` | 验签 | 43.19 M | 20.6 ms | 48.5 | 20.6 ms | 245 (5 × 49) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Phoenix-SHAKE-128f` | 密钥生成 | 36157 | 1720 KiB | 1824 KiB |
| `Phoenix-SHAKE-128f` | 签名 | 36157 | 1708 KiB | 1820 KiB |
| `Phoenix-SHAKE-128f` | 验签 | 36157 | 1712 KiB | 1776 KiB |
| `Phoenix-SHAKE-128s` | 密钥生成 | 36285 | 1676 KiB | 1804 KiB |
| `Phoenix-SHAKE-128s` | 签名 | 36285 | 1712 KiB | 1776 KiB |
| `Phoenix-SHAKE-128s` | 验签 | 36285 | 1716 KiB | 1780 KiB |
| `Phoenix-SHAKE-192f` | 密钥生成 | 37101 | 1744 KiB | 1820 KiB |
| `Phoenix-SHAKE-192f` | 签名 | 37101 | 1744 KiB | 1832 KiB |
| `Phoenix-SHAKE-192f` | 验签 | 37101 | 1744 KiB | 1812 KiB |
| `Phoenix-SHAKE-192s` | 密钥生成 | 37037 | 1724 KiB | 1812 KiB |
| `Phoenix-SHAKE-192s` | 签名 | 37037 | 1724 KiB | 1792 KiB |
| `Phoenix-SHAKE-192s` | 验签 | 37037 | 1732 KiB | 1800 KiB |
| `Phoenix-SHAKE-256f` | 密钥生成 | 37165 | 1764 KiB | 1832 KiB |
| `Phoenix-SHAKE-256f` | 签名 | 37165 | 1768 KiB | 1832 KiB |
| `Phoenix-SHAKE-256f` | 验签 | 37165 | 1740 KiB | 1860 KiB |
| `Phoenix-SHAKE-256s` | 密钥生成 | 37101 | 1744 KiB | 1832 KiB |
| `Phoenix-SHAKE-256s` | 签名 | 37101 | 1728 KiB | 1824 KiB |
| `Phoenix-SHAKE-256s` | 验签 | 37101 | 1744 KiB | 1812 KiB |
| `Phoenix-SHAKE-384f` | 密钥生成 | 37741 | 1788 KiB | 1880 KiB |
| `Phoenix-SHAKE-384f` | 签名 | 37741 | 1804 KiB | 1868 KiB |
| `Phoenix-SHAKE-384f` | 验签 | 37741 | 1764 KiB | 1900 KiB |
| `Phoenix-SHAKE-384s` | 密钥生成 | 37861 | 1740 KiB | 1868 KiB |
| `Phoenix-SHAKE-384s` | 签名 | 37861 | 1720 KiB | 1848 KiB |
| `Phoenix-SHAKE-384s` | 验签 | 37861 | 1772 KiB | 1844 KiB |
| `Phoenix-SHAKE-512f` | 密钥生成 | 38437 | 1656 KiB | 1796 KiB |
| `Phoenix-SHAKE-512f` | 签名 | 38437 | 1708 KiB | 1940 KiB |
| `Phoenix-SHAKE-512f` | 验签 | 38437 | 1856 KiB | 1932 KiB |
| `Phoenix-SHAKE-512s` | 密钥生成 | 38317 | 1812 KiB | 1916 KiB |
| `Phoenix-SHAKE-512s` | 签名 | 38317 | 1812 KiB | 1880 KiB |
| `Phoenix-SHAKE-512s` | 验签 | 38317 | 1808 KiB | 1924 KiB |
| `Phoenix-SM3-128f` | 密钥生成 | – | 1736 KiB | 1800 KiB |
| `Phoenix-SM3-128f` | 签名 | – | 1720 KiB | 1804 KiB |
| `Phoenix-SM3-128f` | 验签 | – | 1728 KiB | 1792 KiB |
| `Phoenix-SM3-128s` | 密钥生成 | – | 1728 KiB | 1792 KiB |
| `Phoenix-SM3-128s` | 签名 | – | 1716 KiB | 1780 KiB |
| `Phoenix-SM3-128s` | 验签 | – | 1708 KiB | 1816 KiB |
| `Phoenix-SM3-192f` | 密钥生成 | – | 1724 KiB | 1840 KiB |
| `Phoenix-SM3-192f` | 签名 | – | 1740 KiB | 1804 KiB |
| `Phoenix-SM3-192f` | 验签 | – | 1732 KiB | 1840 KiB |
| `Phoenix-SM3-192s` | 密钥生成 | – | 1728 KiB | 1796 KiB |
| `Phoenix-SM3-192s` | 签名 | – | 1724 KiB | 1792 KiB |
| `Phoenix-SM3-192s` | 验签 | – | 1716 KiB | 1780 KiB |
| `Phoenix-SM3-256f` | 密钥生成 | – | 1732 KiB | 1856 KiB |
| `Phoenix-SM3-256f` | 签名 | – | 1744 KiB | 1844 KiB |
| `Phoenix-SM3-256f` | 验签 | – | 1768 KiB | 1852 KiB |
| `Phoenix-SM3-256s` | 密钥生成 | – | 1724 KiB | 1824 KiB |
| `Phoenix-SM3-256s` | 签名 | – | 1732 KiB | 1836 KiB |
| `Phoenix-SM3-256s` | 验签 | – | 1736 KiB | 1816 KiB |
| `Phoenix-SM3-384f` | 密钥生成 | – | 1776 KiB | 1884 KiB |
| `Phoenix-SM3-384f` | 签名 | – | 1804 KiB | 1904 KiB |
| `Phoenix-SM3-384f` | 验签 | – | 1812 KiB | 1880 KiB |
| `Phoenix-SM3-384s` | 密钥生成 | – | 1756 KiB | 1828 KiB |
| `Phoenix-SM3-384s` | 签名 | – | 1756 KiB | 1820 KiB |
| `Phoenix-SM3-384s` | 验签 | – | 1692 KiB | 1824 KiB |
| `Phoenix-SM3-512f` | 密钥生成 | – | 1700 KiB | 1800 KiB |
| `Phoenix-SM3-512f` | 签名 | – | 1736 KiB | 1936 KiB |
| `Phoenix-SM3-512f` | 验签 | – | 1832 KiB | 1964 KiB |
| `Phoenix-SM3-512s` | 密钥生成 | – | 1808 KiB | 1892 KiB |
| `Phoenix-SM3-512s` | 签名 | – | 1836 KiB | 1924 KiB |
| `Phoenix-SM3-512s` | 验签 | – | 1840 KiB | 1924 KiB |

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
| `Phoenix-SM3-128f` | 签名 | 4.1% | 0.0% | drng 1, pseudoXOF 618 |
| `Phoenix-SM3-128f` | 验签 | 1.3% | 0.0% | pseudoXOF 20 |
| `Phoenix-SM3-128s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-128s` | 签名 | 5.3% | 0.0% | drng 1, pseudoXOF 1.3e+04 |
| `Phoenix-SM3-128s` | 验签 | 0.5% | 0.0% | pseudoXOF 13 |
| `Phoenix-SM3-192f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-192f` | 签名 | 0.3% | 0.0% | drng 1, pseudoXOF 144 |
| `Phoenix-SM3-192f` | 验签 | 0.7% | 0.0% | pseudoXOF 20 |
| `Phoenix-SM3-192s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-192s` | 签名 | 0.9% | 0.0% | drng 1, pseudoXOF 7.13e+03 |
| `Phoenix-SM3-192s` | 验签 | 0.2% | 0.0% | pseudoXOF 12 |
| `Phoenix-SM3-256f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-256f` | 签名 | 2.0% | 0.0% | drng 1, pseudoXOF 851 |
| `Phoenix-SM3-256f` | 验签 | 0.5% | 0.0% | pseudoXOF 19 |
| `Phoenix-SM3-256s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-256s` | 签名 | 12% | 0.0% | drng 1, pseudoXOF 4.83e+04 |
| `Phoenix-SM3-256s` | 验签 | 0.2% | 0.0% | pseudoXOF 14 |
| `Phoenix-SM3-384f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-384f` | 签名 | 0.0% | 0.0% | drng 1, pseudoXOF 19 |
| `Phoenix-SM3-384f` | 验签 | 0.3% | 0.0% | pseudoXOF 20 |
| `Phoenix-SM3-384s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-384s` | 签名 | 2.0% | 0.0% | drng 1, pseudoXOF 1.08e+04 |
| `Phoenix-SM3-384s` | 验签 | 0.2% | 0.0% | pseudoXOF 14 |
| `Phoenix-SM3-512f` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-512f` | 签名 | 4.8% | 0.0% | drng 1, pseudoXOF 6.51e+03 |
| `Phoenix-SM3-512f` | 验签 | 0.2% | 0.0% | pseudoXOF 20 |
| `Phoenix-SM3-512s` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Phoenix-SM3-512s` | 签名 | 8.1% | 0.0% | drng 1, pseudoXOF 4.78e+04 |
| `Phoenix-SM3-512s` | 验签 | 0.5% | 0.0% | pseudoXOF 11 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Phoenix-SHAKE-128f` | KAT 日志（sha256 `33712e9ccf79c79d…`） | `kat/sign-19/Phoenix-SHAKE-128f.log` |
| `Phoenix-SHAKE-128f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-128f__keygen.json` |
| `Phoenix-SHAKE-128f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-128f__sign.json` |
| `Phoenix-SHAKE-128f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-128f__verify.json` |
| `Phoenix-SHAKE-128f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128f__keygen.json` |
| `Phoenix-SHAKE-128f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128f__sign.json` |
| `Phoenix-SHAKE-128f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128f__verify.json` |
| `Phoenix-SHAKE-128s` | KAT 日志（sha256 `d9d52d2b659bdf88…`） | `kat/sign-19/Phoenix-SHAKE-128s.log` |
| `Phoenix-SHAKE-128s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-128s__keygen.json` |
| `Phoenix-SHAKE-128s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-128s__sign.json` |
| `Phoenix-SHAKE-128s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-128s__verify.json` |
| `Phoenix-SHAKE-128s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128s__keygen.json` |
| `Phoenix-SHAKE-128s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128s__sign.json` |
| `Phoenix-SHAKE-128s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-128s__verify.json` |
| `Phoenix-SHAKE-192f` | KAT 日志（sha256 `f4c56f03e2032031…`） | `kat/sign-19/Phoenix-SHAKE-192f.log` |
| `Phoenix-SHAKE-192f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-192f__keygen.json` |
| `Phoenix-SHAKE-192f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-192f__sign.json` |
| `Phoenix-SHAKE-192f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-192f__verify.json` |
| `Phoenix-SHAKE-192f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192f__keygen.json` |
| `Phoenix-SHAKE-192f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192f__sign.json` |
| `Phoenix-SHAKE-192f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192f__verify.json` |
| `Phoenix-SHAKE-192s` | KAT 日志（sha256 `57c550c743e5ce11…`） | `kat/sign-19/Phoenix-SHAKE-192s.log` |
| `Phoenix-SHAKE-192s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-192s__keygen.json` |
| `Phoenix-SHAKE-192s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-192s__sign.json` |
| `Phoenix-SHAKE-192s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-192s__verify.json` |
| `Phoenix-SHAKE-192s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192s__keygen.json` |
| `Phoenix-SHAKE-192s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192s__sign.json` |
| `Phoenix-SHAKE-192s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-192s__verify.json` |
| `Phoenix-SHAKE-256f` | KAT 日志（sha256 `9ad07dbd3b6592cc…`） | `kat/sign-19/Phoenix-SHAKE-256f.log` |
| `Phoenix-SHAKE-256f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-256f__keygen.json` |
| `Phoenix-SHAKE-256f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-256f__sign.json` |
| `Phoenix-SHAKE-256f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-256f__verify.json` |
| `Phoenix-SHAKE-256f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256f__keygen.json` |
| `Phoenix-SHAKE-256f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256f__sign.json` |
| `Phoenix-SHAKE-256f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256f__verify.json` |
| `Phoenix-SHAKE-256s` | KAT 日志（sha256 `abaf9597cf1bbbdb…`） | `kat/sign-19/Phoenix-SHAKE-256s.log` |
| `Phoenix-SHAKE-256s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-256s__keygen.json` |
| `Phoenix-SHAKE-256s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-256s__sign.json` |
| `Phoenix-SHAKE-256s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-256s__verify.json` |
| `Phoenix-SHAKE-256s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256s__keygen.json` |
| `Phoenix-SHAKE-256s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256s__sign.json` |
| `Phoenix-SHAKE-256s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-256s__verify.json` |
| `Phoenix-SHAKE-384f` | KAT 日志（sha256 `ffa3f642ceba8c0a…`） | `kat/sign-19/Phoenix-SHAKE-384f.log` |
| `Phoenix-SHAKE-384f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-384f__keygen.json` |
| `Phoenix-SHAKE-384f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-384f__sign.json` |
| `Phoenix-SHAKE-384f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-384f__verify.json` |
| `Phoenix-SHAKE-384f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384f__keygen.json` |
| `Phoenix-SHAKE-384f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384f__sign.json` |
| `Phoenix-SHAKE-384f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384f__verify.json` |
| `Phoenix-SHAKE-384s` | KAT 日志（sha256 `07ceec279da5ed72…`） | `kat/sign-19/Phoenix-SHAKE-384s.log` |
| `Phoenix-SHAKE-384s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-384s__keygen.json` |
| `Phoenix-SHAKE-384s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-384s__sign.json` |
| `Phoenix-SHAKE-384s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-384s__verify.json` |
| `Phoenix-SHAKE-384s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384s__keygen.json` |
| `Phoenix-SHAKE-384s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384s__sign.json` |
| `Phoenix-SHAKE-384s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-384s__verify.json` |
| `Phoenix-SHAKE-512f` | KAT 日志（sha256 `69ea45cc0affdc37…`） | `kat/sign-19/Phoenix-SHAKE-512f.log` |
| `Phoenix-SHAKE-512f` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-512f__keygen.json` |
| `Phoenix-SHAKE-512f` | 签名计时 | `records/sign-19/Phoenix-SHAKE-512f__sign.json` |
| `Phoenix-SHAKE-512f` | 验签计时 | `records/sign-19/Phoenix-SHAKE-512f__verify.json` |
| `Phoenix-SHAKE-512f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512f__keygen.json` |
| `Phoenix-SHAKE-512f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512f__sign.json` |
| `Phoenix-SHAKE-512f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512f__verify.json` |
| `Phoenix-SHAKE-512s` | KAT 日志（sha256 `98c33d1867e1de95…`） | `kat/sign-19/Phoenix-SHAKE-512s.log` |
| `Phoenix-SHAKE-512s` | 密钥生成计时 | `records/sign-19/Phoenix-SHAKE-512s__keygen.json` |
| `Phoenix-SHAKE-512s` | 签名计时 | `records/sign-19/Phoenix-SHAKE-512s__sign.json` |
| `Phoenix-SHAKE-512s` | 验签计时 | `records/sign-19/Phoenix-SHAKE-512s__verify.json` |
| `Phoenix-SHAKE-512s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512s__keygen.json` |
| `Phoenix-SHAKE-512s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512s__sign.json` |
| `Phoenix-SHAKE-512s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SHAKE-512s__verify.json` |
| `Phoenix-SM3-128f` | KAT 日志（sha256 `38d839c3e2e37d5c…`） | `kat/sign-19/Phoenix-SM3-128f.log` |
| `Phoenix-SM3-128f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-128f__keygen.json` |
| `Phoenix-SM3-128f` | 签名计时 | `records/sign-19/Phoenix-SM3-128f__sign.json` |
| `Phoenix-SM3-128f` | 验签计时 | `records/sign-19/Phoenix-SM3-128f__verify.json` |
| `Phoenix-SM3-128f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-128f__keygen.json` |
| `Phoenix-SM3-128f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-128f__sign.json` |
| `Phoenix-SM3-128f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-128f__verify.json` |
| `Phoenix-SM3-128s` | KAT 日志（sha256 `f166029062654da7…`） | `kat/sign-19/Phoenix-SM3-128s.log` |
| `Phoenix-SM3-128s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-128s__keygen.json` |
| `Phoenix-SM3-128s` | 签名计时 | `records/sign-19/Phoenix-SM3-128s__sign.json` |
| `Phoenix-SM3-128s` | 验签计时 | `records/sign-19/Phoenix-SM3-128s__verify.json` |
| `Phoenix-SM3-128s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-128s__keygen.json` |
| `Phoenix-SM3-128s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-128s__sign.json` |
| `Phoenix-SM3-128s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-128s__verify.json` |
| `Phoenix-SM3-192f` | KAT 日志（sha256 `b7186300a7f7c32f…`） | `kat/sign-19/Phoenix-SM3-192f.log` |
| `Phoenix-SM3-192f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-192f__keygen.json` |
| `Phoenix-SM3-192f` | 签名计时 | `records/sign-19/Phoenix-SM3-192f__sign.json` |
| `Phoenix-SM3-192f` | 验签计时 | `records/sign-19/Phoenix-SM3-192f__verify.json` |
| `Phoenix-SM3-192f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-192f__keygen.json` |
| `Phoenix-SM3-192f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-192f__sign.json` |
| `Phoenix-SM3-192f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-192f__verify.json` |
| `Phoenix-SM3-192s` | KAT 日志（sha256 `9d9954e8b1f5e881…`） | `kat/sign-19/Phoenix-SM3-192s.log` |
| `Phoenix-SM3-192s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-192s__keygen.json` |
| `Phoenix-SM3-192s` | 签名计时 | `records/sign-19/Phoenix-SM3-192s__sign.json` |
| `Phoenix-SM3-192s` | 验签计时 | `records/sign-19/Phoenix-SM3-192s__verify.json` |
| `Phoenix-SM3-192s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-192s__keygen.json` |
| `Phoenix-SM3-192s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-192s__sign.json` |
| `Phoenix-SM3-192s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-192s__verify.json` |
| `Phoenix-SM3-256f` | KAT 日志（sha256 `5fb1e75749eca822…`） | `kat/sign-19/Phoenix-SM3-256f.log` |
| `Phoenix-SM3-256f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-256f__keygen.json` |
| `Phoenix-SM3-256f` | 签名计时 | `records/sign-19/Phoenix-SM3-256f__sign.json` |
| `Phoenix-SM3-256f` | 验签计时 | `records/sign-19/Phoenix-SM3-256f__verify.json` |
| `Phoenix-SM3-256f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-256f__keygen.json` |
| `Phoenix-SM3-256f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-256f__sign.json` |
| `Phoenix-SM3-256f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-256f__verify.json` |
| `Phoenix-SM3-256s` | KAT 日志（sha256 `aeab9f70c73d28a6…`） | `kat/sign-19/Phoenix-SM3-256s.log` |
| `Phoenix-SM3-256s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-256s__keygen.json` |
| `Phoenix-SM3-256s` | 签名计时 | `records/sign-19/Phoenix-SM3-256s__sign.json` |
| `Phoenix-SM3-256s` | 验签计时 | `records/sign-19/Phoenix-SM3-256s__verify.json` |
| `Phoenix-SM3-256s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-256s__keygen.json` |
| `Phoenix-SM3-256s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-256s__sign.json` |
| `Phoenix-SM3-256s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-256s__verify.json` |
| `Phoenix-SM3-384f` | KAT 日志（sha256 `f1454f14620520df…`） | `kat/sign-19/Phoenix-SM3-384f.log` |
| `Phoenix-SM3-384f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-384f__keygen.json` |
| `Phoenix-SM3-384f` | 签名计时 | `records/sign-19/Phoenix-SM3-384f__sign.json` |
| `Phoenix-SM3-384f` | 验签计时 | `records/sign-19/Phoenix-SM3-384f__verify.json` |
| `Phoenix-SM3-384f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-384f__keygen.json` |
| `Phoenix-SM3-384f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-384f__sign.json` |
| `Phoenix-SM3-384f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-384f__verify.json` |
| `Phoenix-SM3-384s` | KAT 日志（sha256 `e95b1f9637acff3e…`） | `kat/sign-19/Phoenix-SM3-384s.log` |
| `Phoenix-SM3-384s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-384s__keygen.json` |
| `Phoenix-SM3-384s` | 签名计时 | `records/sign-19/Phoenix-SM3-384s__sign.json` |
| `Phoenix-SM3-384s` | 验签计时 | `records/sign-19/Phoenix-SM3-384s__verify.json` |
| `Phoenix-SM3-384s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-384s__keygen.json` |
| `Phoenix-SM3-384s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-384s__sign.json` |
| `Phoenix-SM3-384s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-384s__verify.json` |
| `Phoenix-SM3-512f` | KAT 日志（sha256 `79d8c88f28eee52e…`） | `kat/sign-19/Phoenix-SM3-512f.log` |
| `Phoenix-SM3-512f` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-512f__keygen.json` |
| `Phoenix-SM3-512f` | 签名计时 | `records/sign-19/Phoenix-SM3-512f__sign.json` |
| `Phoenix-SM3-512f` | 验签计时 | `records/sign-19/Phoenix-SM3-512f__verify.json` |
| `Phoenix-SM3-512f` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-512f__keygen.json` |
| `Phoenix-SM3-512f` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-512f__sign.json` |
| `Phoenix-SM3-512f` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-512f__verify.json` |
| `Phoenix-SM3-512s` | KAT 日志（sha256 `01bf6b38ffc539b5…`） | `kat/sign-19/Phoenix-SM3-512s.log` |
| `Phoenix-SM3-512s` | 密钥生成计时 | `records/sign-19/Phoenix-SM3-512s__keygen.json` |
| `Phoenix-SM3-512s` | 签名计时 | `records/sign-19/Phoenix-SM3-512s__sign.json` |
| `Phoenix-SM3-512s` | 验签计时 | `records/sign-19/Phoenix-SM3-512s__verify.json` |
| `Phoenix-SM3-512s` | 密钥生成哈希剖析 | `profile/sign-19/Phoenix-SM3-512s__keygen.json` |
| `Phoenix-SM3-512s` | 签名哈希剖析 | `profile/sign-19/Phoenix-SM3-512s__sign.json` |
| `Phoenix-SM3-512s` | 验签哈希剖析 | `profile/sign-19/Phoenix-SM3-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
