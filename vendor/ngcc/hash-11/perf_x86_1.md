# hash-11 Garnet：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-11` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101538925484527616.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Garnet
- 测量的实现版本：参考实现
- 参数集：`Garnet_512_Cap512`, `Garnet_512_Cap640`, `Garnet_512_Cap768`, `Garnet_512_Cap896`, `Garnet_512_Cap1024`, `Garnet_768`, `Garnet_1024`, `Garnet_1024_DM4x4`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 12th Gen Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 频率 | 最高 2.10 GHz，调速器为 performance，关闭 turbo，关闭 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake version 3.31.6 |
| 测量活动开始 / 结束（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-11/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Garnet_512_Cap512` | guide | PASS |
| `Garnet_512_Cap640` | guide | PASS |
| `Garnet_512_Cap768` | guide | PASS |
| `Garnet_512_Cap896` | guide | PASS |
| `Garnet_512_Cap1024` | guide | PASS |
| `Garnet_768` | guide | PASS |
| `Garnet_1024` | guide | PASS |
| `Garnet_1024_DM4x4` | harness-default | MISMATCH [1]（未计时） |

[1] 缺少参考源码：提交包附带第二组 1024 位 KAT（DM4x4，看起来是速率为 512 位的变体），其唯一代码是优化目录中的 x86-64 汇编；测试框架的该标签复用 Garnet_1024 的 C 源码，因此其计时会与 Garnet_1024 重复（hash-11/pseudocode.md，差异 3）。

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Garnet_512_Cap512` | 32 B | 18.6 k | 582.6 | 8.91 µs | 3.6 | 100000 (5 × 20000) |
| `Garnet_512_Cap512` | 128 B | 29.6 k | 231.1 | 14.1 µs | 9.1 | 100000 (5 × 20000) |
| `Garnet_512_Cap512` | 512 B | 62.3 k | 121.6 | 29.7 µs | 17.2 | 100000 (5 × 20000) |
| `Garnet_512_Cap512` | 1024 B | 105.9 k | 103.5 | 50.6 µs | 20.2 | 83600 (5 × 16720) |
| `Garnet_512_Cap512` | 4096 B | 367.3 k | 89.7 | 175 µs | 23.3 | 27125 (5 × 5425) |
| `Garnet_512_Cap512` | 8192 B | 715.9 k | 87.4 | 342 µs | 24.0 | 14190 (5 × 2838) |
| `Garnet_512_Cap512` | 16384 B | 1.41 M | 86.3 | 675 µs | 24.3 | 7255 (5 × 1451) |
| `Garnet_512_Cap512` | 65536 B | 5.61 M | 85.5 | 2.68 ms | 24.5 | 1845 (5 × 369) |
| `Garnet_512_Cap640` | 32 B | 19.0 k | 594.7 | 9.09 µs | 3.5 | 100000 (5 × 20000) |
| `Garnet_512_Cap640` | 128 B | 24.1 k | 188.4 | 11.5 µs | 11.1 | 100000 (5 × 20000) |
| `Garnet_512_Cap640` | 512 B | 51.4 k | 100.4 | 24.5 µs | 20.9 | 100000 (5 × 20000) |
| `Garnet_512_Cap640` | 1024 B | 84.2 k | 82.2 | 40.2 µs | 25.5 | 100000 (5 × 20000) |
| `Garnet_512_Cap640` | 4096 B | 296.6 k | 72.4 | 142 µs | 28.9 | 33220 (5 × 6644) |
| `Garnet_512_Cap640` | 8192 B | 574.5 k | 70.1 | 274 µs | 29.9 | 17550 (5 × 3510) |
| `Garnet_512_Cap640` | 16384 B | 1.13 M | 69.0 | 540 µs | 30.3 | 9025 (5 × 1805) |
| `Garnet_512_Cap640` | 65536 B | 4.58 M | 70.0 | 2.19 ms | 29.9 | 2290 (5 × 458) |
| `Garnet_512_Cap768` | 32 B | 18.6 k | 582.7 | 8.91 µs | 3.6 | 100000 (5 × 20000) |
| `Garnet_512_Cap768` | 128 B | 24.1 k | 188.4 | 11.5 µs | 11.1 | 100000 (5 × 20000) |
| `Garnet_512_Cap768` | 512 B | 46.0 k | 89.8 | 22 µs | 23.3 | 100000 (5 × 20000) |
| `Garnet_512_Cap768` | 1024 B | 73.2 k | 71.5 | 35 µs | 29.3 | 100000 (5 × 20000) |
| `Garnet_512_Cap768` | 4096 B | 247.7 k | 60.5 | 119 µs | 34.3 | 39320 (5 × 7864) |
| `Garnet_512_Cap768` | 8192 B | 482.2 k | 58.9 | 230 µs | 35.6 | 20765 (5 × 4153) |
| `Garnet_512_Cap768` | 16384 B | 945.7 k | 57.7 | 452 µs | 36.3 | 10755 (5 × 2151) |
| `Garnet_512_Cap768` | 65536 B | 3.74 M | 57.1 | 1.79 ms | 36.6 | 2715 (5 × 543) |
| `Garnet_512_Cap896` | 32 B | 18.6 k | 582.2 | 8.9 µs | 3.6 | 100000 (5 × 20000) |
| `Garnet_512_Cap896` | 128 B | 24.1 k | 188.4 | 11.5 µs | 11.1 | 100000 (5 × 20000) |
| `Garnet_512_Cap896` | 512 B | 40.5 k | 79.1 | 19.4 µs | 26.5 | 100000 (5 × 20000) |
| `Garnet_512_Cap896` | 1024 B | 67.8 k | 66.2 | 32.4 µs | 31.6 | 100000 (5 × 20000) |
| `Garnet_512_Cap896` | 4096 B | 215.1 k | 52.5 | 103 µs | 39.9 | 44750 (5 × 8950) |
| `Garnet_512_Cap896` | 8192 B | 416.9 k | 50.9 | 199 µs | 41.1 | 23855 (5 × 4771) |
| `Garnet_512_Cap896` | 16384 B | 826.0 k | 50.4 | 395 µs | 41.5 | 12380 (5 × 2476) |
| `Garnet_512_Cap896` | 65536 B | 3.22 M | 49.1 | 1.54 ms | 42.6 | 3170 (5 × 634) |
| `Garnet_512_Cap1024` | 32 B | 11.3 k | 353.0 | 5.4 µs | 5.9 | 100000 (5 × 20000) |
| `Garnet_512_Cap1024` | 128 B | 14.6 k | 114.0 | 6.97 µs | 18.4 | 100000 (5 × 20000) |
| `Garnet_512_Cap1024` | 512 B | 24.5 k | 47.9 | 11.7 µs | 43.7 | 100000 (5 × 20000) |
| `Garnet_512_Cap1024` | 1024 B | 37.7 k | 36.8 | 18 µs | 56.8 | 100000 (5 × 20000) |
| `Garnet_512_Cap1024` | 4096 B | 116.8 k | 28.5 | 55.8 µs | 73.4 | 76835 (5 × 15367) |
| `Garnet_512_Cap1024` | 8192 B | 222.1 k | 27.1 | 106 µs | 77.2 | 42930 (5 × 8586) |
| `Garnet_512_Cap1024` | 16384 B | 432.9 k | 26.4 | 207 µs | 79.2 | 22475 (5 × 4495) |
| `Garnet_512_Cap1024` | 65536 B | 1.70 M | 26.0 | 813 µs | 80.6 | 5855 (5 × 1171) |
| `Garnet_768` | 32 B | 10.9 k | 339.4 | 5.19 µs | 6.2 | 100000 (5 × 20000) |
| `Garnet_768` | 128 B | 17.3 k | 135.0 | 8.26 µs | 15.5 | 100000 (5 × 20000) |
| `Garnet_768` | 512 B | 36.5 k | 71.3 | 17.4 µs | 29.3 | 37005 (5 × 7401) |
| `Garnet_768` | 1024 B | 62.1 k | 60.6 | 29.7 µs | 34.5 | 100000 (5 × 20000) |
| `Garnet_768` | 4096 B | 215.4 k | 52.6 | 103 µs | 39.8 | 44855 (5 × 8971) |
| `Garnet_768` | 8192 B | 419.7 k | 51.2 | 200 µs | 40.9 | 23645 (5 × 4729) |
| `Garnet_768` | 16384 B | 828.4 k | 50.6 | 396 µs | 41.4 | 12225 (5 × 2445) |
| `Garnet_768` | 65536 B | 3.29 M | 50.3 | 1.57 ms | 41.7 | 3080 (5 × 616) |
| `Garnet_1024` | 32 B | 48.4 k | 1511.6 | 23.1 µs | 1.4 | 100000 (5 × 20000) |
| `Garnet_1024` | 128 B | 62.7 k | 489.5 | 29.9 µs | 4.3 | 100000 (5 × 20000) |
| `Garnet_1024` | 512 B | 106.1 k | 207.2 | 50.7 µs | 10.1 | 80645 (5 × 16129) |
| `Garnet_1024` | 1024 B | 179.7 k | 175.5 | 85.8 µs | 11.9 | 50230 (5 × 10046) |
| `Garnet_1024` | 4096 B | 574.6 k | 140.3 | 274 µs | 14.9 | 17020 (5 × 3404) |
| `Garnet_1024` | 8192 B | 1.12 M | 136.3 | 533 µs | 15.4 | 8890 (5 × 1778) |
| `Garnet_1024` | 16384 B | 2.18 M | 132.9 | 1.04 ms | 15.7 | 4580 (5 × 916) |
| `Garnet_1024` | 65536 B | 8.63 M | 131.6 | 4.12 ms | 15.9 | 1170 (5 × 234) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Garnet_512_Cap512` | hash_32 | 42481 | 1720 KiB | 1788 KiB |
| `Garnet_512_Cap512` | hash_128 | 42481 | 1712 KiB | 1776 KiB |
| `Garnet_512_Cap512` | hash_512 | 42481 | 1716 KiB | 1800 KiB |
| `Garnet_512_Cap512` | hash_1024 | 42481 | 1724 KiB | 1812 KiB |
| `Garnet_512_Cap512` | hash_4096 | 42481 | 1696 KiB | 1764 KiB |
| `Garnet_512_Cap512` | hash_8192 | 42481 | 1708 KiB | 1816 KiB |
| `Garnet_512_Cap512` | hash_16384 | 42481 | 1728 KiB | 1820 KiB |
| `Garnet_512_Cap512` | hash_65536 | 42481 | 1764 KiB | 1936 KiB |
| `Garnet_512_Cap640` | hash_32 | 42481 | 1720 KiB | 1784 KiB |
| `Garnet_512_Cap640` | hash_128 | 42481 | 1696 KiB | 1760 KiB |
| `Garnet_512_Cap640` | hash_512 | 42481 | 1692 KiB | 1788 KiB |
| `Garnet_512_Cap640` | hash_1024 | 42481 | 1704 KiB | 1804 KiB |
| `Garnet_512_Cap640` | hash_4096 | 42481 | 1728 KiB | 1796 KiB |
| `Garnet_512_Cap640` | hash_8192 | 42481 | 1728 KiB | 1816 KiB |
| `Garnet_512_Cap640` | hash_16384 | 42481 | 1740 KiB | 1844 KiB |
| `Garnet_512_Cap640` | hash_65536 | 42481 | 1780 KiB | 1908 KiB |
| `Garnet_512_Cap768` | hash_32 | 42609 | 1720 KiB | 1800 KiB |
| `Garnet_512_Cap768` | hash_128 | 42609 | 1696 KiB | 1804 KiB |
| `Garnet_512_Cap768` | hash_512 | 42609 | 1724 KiB | 1808 KiB |
| `Garnet_512_Cap768` | hash_1024 | 42609 | 1704 KiB | 1816 KiB |
| `Garnet_512_Cap768` | hash_4096 | 42609 | 1720 KiB | 1788 KiB |
| `Garnet_512_Cap768` | hash_8192 | 42609 | 1716 KiB | 1788 KiB |
| `Garnet_512_Cap768` | hash_16384 | 42609 | 1712 KiB | 1792 KiB |
| `Garnet_512_Cap768` | hash_65536 | 42609 | 1788 KiB | 1916 KiB |
| `Garnet_512_Cap896` | hash_32 | 42673 | 1712 KiB | 1788 KiB |
| `Garnet_512_Cap896` | hash_128 | 42673 | 1684 KiB | 1808 KiB |
| `Garnet_512_Cap896` | hash_512 | 42673 | 1712 KiB | 1776 KiB |
| `Garnet_512_Cap896` | hash_1024 | 42673 | 1720 KiB | 1804 KiB |
| `Garnet_512_Cap896` | hash_4096 | 42673 | 1704 KiB | 1808 KiB |
| `Garnet_512_Cap896` | hash_8192 | 42673 | 1708 KiB | 1824 KiB |
| `Garnet_512_Cap896` | hash_16384 | 42673 | 1732 KiB | 1812 KiB |
| `Garnet_512_Cap896` | hash_65536 | 42673 | 1764 KiB | 1940 KiB |
| `Garnet_512_Cap1024` | hash_32 | 41585 | 1700 KiB | 1764 KiB |
| `Garnet_512_Cap1024` | hash_128 | 41585 | 1708 KiB | 1800 KiB |
| `Garnet_512_Cap1024` | hash_512 | 41585 | 1684 KiB | 1808 KiB |
| `Garnet_512_Cap1024` | hash_1024 | 41585 | 1716 KiB | 1792 KiB |
| `Garnet_512_Cap1024` | hash_4096 | 41585 | 1688 KiB | 1816 KiB |
| `Garnet_512_Cap1024` | hash_8192 | 41585 | 1720 KiB | 1792 KiB |
| `Garnet_512_Cap1024` | hash_16384 | 41585 | 1732 KiB | 1844 KiB |
| `Garnet_512_Cap1024` | hash_65536 | 41585 | 1764 KiB | 1928 KiB |
| `Garnet_768` | hash_32 | 41537 | 1724 KiB | 1792 KiB |
| `Garnet_768` | hash_128 | 41537 | 1712 KiB | 1776 KiB |
| `Garnet_768` | hash_512 | 41537 | 1676 KiB | 1804 KiB |
| `Garnet_768` | hash_1024 | 41537 | 1708 KiB | 1776 KiB |
| `Garnet_768` | hash_4096 | 41537 | 1728 KiB | 1796 KiB |
| `Garnet_768` | hash_8192 | 41537 | 1692 KiB | 1824 KiB |
| `Garnet_768` | hash_16384 | 41537 | 1736 KiB | 1836 KiB |
| `Garnet_768` | hash_65536 | 41537 | 1692 KiB | 1884 KiB |
| `Garnet_1024` | hash_32 | 41537 | 1704 KiB | 1800 KiB |
| `Garnet_1024` | hash_128 | 41537 | 1712 KiB | 1804 KiB |
| `Garnet_1024` | hash_512 | 41537 | 1676 KiB | 1804 KiB |
| `Garnet_1024` | hash_1024 | 41537 | 1720 KiB | 1812 KiB |
| `Garnet_1024` | hash_4096 | 41537 | 1708 KiB | 1812 KiB |
| `Garnet_1024` | hash_8192 | 41537 | 1724 KiB | 1828 KiB |
| `Garnet_1024` | hash_16384 | 41537 | 1736 KiB | 1816 KiB |
| `Garnet_1024` | hash_65536 | 41537 | 1768 KiB | 1928 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Garnet_512_Cap512` | KAT 日志（sha256 `da167e6706232940…`） | `kat/hash-11/Garnet_512_Cap512.log` |
| `Garnet_512_Cap512` | 计时 hash_1024 | `records/hash-11/Garnet_512_Cap512__hash_1024.json` |
| `Garnet_512_Cap512` | 计时 hash_128 | `records/hash-11/Garnet_512_Cap512__hash_128.json` |
| `Garnet_512_Cap512` | 计时 hash_16384 | `records/hash-11/Garnet_512_Cap512__hash_16384.json` |
| `Garnet_512_Cap512` | 计时 hash_32 | `records/hash-11/Garnet_512_Cap512__hash_32.json` |
| `Garnet_512_Cap512` | 计时 hash_4096 | `records/hash-11/Garnet_512_Cap512__hash_4096.json` |
| `Garnet_512_Cap512` | 计时 hash_512 | `records/hash-11/Garnet_512_Cap512__hash_512.json` |
| `Garnet_512_Cap512` | 计时 hash_65536 | `records/hash-11/Garnet_512_Cap512__hash_65536.json` |
| `Garnet_512_Cap512` | 计时 hash_8192 | `records/hash-11/Garnet_512_Cap512__hash_8192.json` |
| `Garnet_512_Cap640` | KAT 日志（sha256 `0d2d3d1c890af10e…`） | `kat/hash-11/Garnet_512_Cap640.log` |
| `Garnet_512_Cap640` | 计时 hash_1024 | `records/hash-11/Garnet_512_Cap640__hash_1024.json` |
| `Garnet_512_Cap640` | 计时 hash_128 | `records/hash-11/Garnet_512_Cap640__hash_128.json` |
| `Garnet_512_Cap640` | 计时 hash_16384 | `records/hash-11/Garnet_512_Cap640__hash_16384.json` |
| `Garnet_512_Cap640` | 计时 hash_32 | `records/hash-11/Garnet_512_Cap640__hash_32.json` |
| `Garnet_512_Cap640` | 计时 hash_4096 | `records/hash-11/Garnet_512_Cap640__hash_4096.json` |
| `Garnet_512_Cap640` | 计时 hash_512 | `records/hash-11/Garnet_512_Cap640__hash_512.json` |
| `Garnet_512_Cap640` | 计时 hash_65536 | `records/hash-11/Garnet_512_Cap640__hash_65536.json` |
| `Garnet_512_Cap640` | 计时 hash_8192 | `records/hash-11/Garnet_512_Cap640__hash_8192.json` |
| `Garnet_512_Cap768` | KAT 日志（sha256 `bf719ede6d88022e…`） | `kat/hash-11/Garnet_512_Cap768.log` |
| `Garnet_512_Cap768` | 计时 hash_1024 | `records/hash-11/Garnet_512_Cap768__hash_1024.json` |
| `Garnet_512_Cap768` | 计时 hash_128 | `records/hash-11/Garnet_512_Cap768__hash_128.json` |
| `Garnet_512_Cap768` | 计时 hash_16384 | `records/hash-11/Garnet_512_Cap768__hash_16384.json` |
| `Garnet_512_Cap768` | 计时 hash_32 | `records/hash-11/Garnet_512_Cap768__hash_32.json` |
| `Garnet_512_Cap768` | 计时 hash_4096 | `records/hash-11/Garnet_512_Cap768__hash_4096.json` |
| `Garnet_512_Cap768` | 计时 hash_512 | `records/hash-11/Garnet_512_Cap768__hash_512.json` |
| `Garnet_512_Cap768` | 计时 hash_65536 | `records/hash-11/Garnet_512_Cap768__hash_65536.json` |
| `Garnet_512_Cap768` | 计时 hash_8192 | `records/hash-11/Garnet_512_Cap768__hash_8192.json` |
| `Garnet_512_Cap896` | KAT 日志（sha256 `d0fd2e725b7e4aa7…`） | `kat/hash-11/Garnet_512_Cap896.log` |
| `Garnet_512_Cap896` | 计时 hash_1024 | `records/hash-11/Garnet_512_Cap896__hash_1024.json` |
| `Garnet_512_Cap896` | 计时 hash_128 | `records/hash-11/Garnet_512_Cap896__hash_128.json` |
| `Garnet_512_Cap896` | 计时 hash_16384 | `records/hash-11/Garnet_512_Cap896__hash_16384.json` |
| `Garnet_512_Cap896` | 计时 hash_32 | `records/hash-11/Garnet_512_Cap896__hash_32.json` |
| `Garnet_512_Cap896` | 计时 hash_4096 | `records/hash-11/Garnet_512_Cap896__hash_4096.json` |
| `Garnet_512_Cap896` | 计时 hash_512 | `records/hash-11/Garnet_512_Cap896__hash_512.json` |
| `Garnet_512_Cap896` | 计时 hash_65536 | `records/hash-11/Garnet_512_Cap896__hash_65536.json` |
| `Garnet_512_Cap896` | 计时 hash_8192 | `records/hash-11/Garnet_512_Cap896__hash_8192.json` |
| `Garnet_512_Cap1024` | KAT 日志（sha256 `ef0dc35f24546151…`） | `kat/hash-11/Garnet_512_Cap1024.log` |
| `Garnet_512_Cap1024` | 计时 hash_1024 | `records/hash-11/Garnet_512_Cap1024__hash_1024.json` |
| `Garnet_512_Cap1024` | 计时 hash_128 | `records/hash-11/Garnet_512_Cap1024__hash_128.json` |
| `Garnet_512_Cap1024` | 计时 hash_16384 | `records/hash-11/Garnet_512_Cap1024__hash_16384.json` |
| `Garnet_512_Cap1024` | 计时 hash_32 | `records/hash-11/Garnet_512_Cap1024__hash_32.json` |
| `Garnet_512_Cap1024` | 计时 hash_4096 | `records/hash-11/Garnet_512_Cap1024__hash_4096.json` |
| `Garnet_512_Cap1024` | 计时 hash_512 | `records/hash-11/Garnet_512_Cap1024__hash_512.json` |
| `Garnet_512_Cap1024` | 计时 hash_65536 | `records/hash-11/Garnet_512_Cap1024__hash_65536.json` |
| `Garnet_512_Cap1024` | 计时 hash_8192 | `records/hash-11/Garnet_512_Cap1024__hash_8192.json` |
| `Garnet_768` | KAT 日志（sha256 `e0175efed77b1aea…`） | `kat/hash-11/Garnet_768.log` |
| `Garnet_768` | 计时 hash_1024 | `records/hash-11/Garnet_768__hash_1024.json` |
| `Garnet_768` | 计时 hash_128 | `records/hash-11/Garnet_768__hash_128.json` |
| `Garnet_768` | 计时 hash_16384 | `records/hash-11/Garnet_768__hash_16384.json` |
| `Garnet_768` | 计时 hash_32 | `records/hash-11/Garnet_768__hash_32.json` |
| `Garnet_768` | 计时 hash_4096 | `records/hash-11/Garnet_768__hash_4096.json` |
| `Garnet_768` | 计时 hash_512 | `records/hash-11/Garnet_768__hash_512.json` |
| `Garnet_768` | 计时 hash_65536 | `records/hash-11/Garnet_768__hash_65536.json` |
| `Garnet_768` | 计时 hash_8192 | `records/hash-11/Garnet_768__hash_8192.json` |
| `Garnet_1024` | KAT 日志（sha256 `ae9f836b30a461d6…`） | `kat/hash-11/Garnet_1024.log` |
| `Garnet_1024` | 计时 hash_1024 | `records/hash-11/Garnet_1024__hash_1024.json` |
| `Garnet_1024` | 计时 hash_128 | `records/hash-11/Garnet_1024__hash_128.json` |
| `Garnet_1024` | 计时 hash_16384 | `records/hash-11/Garnet_1024__hash_16384.json` |
| `Garnet_1024` | 计时 hash_32 | `records/hash-11/Garnet_1024__hash_32.json` |
| `Garnet_1024` | 计时 hash_4096 | `records/hash-11/Garnet_1024__hash_4096.json` |
| `Garnet_1024` | 计时 hash_512 | `records/hash-11/Garnet_1024__hash_512.json` |
| `Garnet_1024` | 计时 hash_65536 | `records/hash-11/Garnet_1024__hash_65536.json` |
| `Garnet_1024` | 计时 hash_8192 | `records/hash-11/Garnet_1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
