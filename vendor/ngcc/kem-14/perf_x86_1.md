# kem-14 DTRU：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-14` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844682350592.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：DTRU
- 实测实现版本：参考实现
- 参数集：`DTRU-648`, `DTRU-648-PACK_PK`, `DTRU-768`, `DTRU-768-PACK_PK`, `DTRU-1024`, `DTRU-1024-PACK_PK`, `DTRU-1536`, `DTRU-1536-PACK_PK`, `DTRU-2048`, `DTRU-2048-PACK_PK`, `DTRU-Light`, `DTRU-Prime`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟 | 最高 2.10 GHz，调频策略为 performance，关闭睿频和 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 评测开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-14/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `DTRU-648` | 指南 | PASS |
| `DTRU-648-PACK_PK` | 指南 | PASS |
| `DTRU-768` | 指南 | PASS |
| `DTRU-768-PACK_PK` | 指南 | PASS |
| `DTRU-1024` | 指南 | PASS |
| `DTRU-1024-PACK_PK` | 指南 | PASS |
| `DTRU-1536` | 指南 | PASS |
| `DTRU-1536-PACK_PK` | 指南 | PASS |
| `DTRU-2048` | 指南 | PASS |
| `DTRU-2048-PACK_PK` | 指南 | PASS |
| `DTRU-Light` | 指南 | PASS |
| `DTRU-Prime` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `DTRU-648` | 密钥生成 | 334.5 k | 160 µs | 6.26e+03 | 160 µs | 29680 (5 × 5936) |
| `DTRU-648` | 封装 | 164.8 k | 78.7 µs | 1.27e+04 | 78.7 µs | 58130 (5 × 11626) |
| `DTRU-648` | 解封装 | 323.2 k | 154 µs | 6.48e+03 | 154 µs | 31075 (5 × 6215) |
| `DTRU-648-PACK_PK` | 密钥生成 | 336.0 k | 161 µs | 6.23e+03 | 160 µs | 29015 (5 × 5803) |
| `DTRU-648-PACK_PK` | 封装 | 179.1 k | 85.6 µs | 1.17e+04 | 85.5 µs | 53795 (5 × 10759) |
| `DTRU-648-PACK_PK` | 解封装 | 337.5 k | 161 µs | 6.2e+03 | 161 µs | 29515 (5 × 5903) |
| `DTRU-768` | 密钥生成 | 293.7 k | 140 µs | 7.13e+03 | 140 µs | 32985 (5 × 6597) |
| `DTRU-768` | 封装 | 196.9 k | 94.1 µs | 1.06e+04 | 94.1 µs | 49400 (5 × 9880) |
| `DTRU-768` | 解封装 | 367.9 k | 176 µs | 5.69e+03 | 176 µs | 26860 (5 × 5372) |
| `DTRU-768-PACK_PK` | 密钥生成 | 298.4 k | 143 µs | 7.02e+03 | 143 µs | 31705 (5 × 6341) |
| `DTRU-768-PACK_PK` | 封装 | 213.9 k | 102 µs | 9.79e+03 | 102 µs | 45165 (5 × 9033) |
| `DTRU-768-PACK_PK` | 解封装 | 385.9 k | 184 µs | 5.42e+03 | 184 µs | 24210 (5 × 4842) |
| `DTRU-1024` | 密钥生成 | 346.4 k | 165 µs | 6.04e+03 | 165 µs | 28130 (5 × 5626) |
| `DTRU-1024` | 封装 | 233.8 k | 112 µs | 8.95e+03 | 112 µs | 41405 (5 × 8281) |
| `DTRU-1024` | 解封装 | 451.0 k | 215 µs | 4.64e+03 | 216 µs | 22000 (5 × 4400) |
| `DTRU-1024-PACK_PK` | 密钥生成 | 351.1 k | 168 µs | 5.96e+03 | 168 µs | 27485 (5 × 5497) |
| `DTRU-1024-PACK_PK` | 封装 | 254.5 k | 122 µs | 8.22e+03 | 122 µs | 37840 (5 × 7568) |
| `DTRU-1024-PACK_PK` | 解封装 | 473.5 k | 226 µs | 4.42e+03 | 226 µs | 19945 (5 × 3989) |
| `DTRU-1536` | 密钥生成 | 460.0 k | 220 µs | 4.55e+03 | 220 µs | 21680 (5 × 4336) |
| `DTRU-1536` | 封装 | 385.8 k | 184 µs | 5.43e+03 | 184 µs | 25705 (5 × 5141) |
| `DTRU-1536` | 解封装 | 731.8 k | 350 µs | 2.86e+03 | 350 µs | 13625 (5 × 2725) |
| `DTRU-1536-PACK_PK` | 密钥生成 | 479.3 k | 229 µs | 4.37e+03 | 230 µs | 20680 (5 × 4136) |
| `DTRU-1536-PACK_PK` | 封装 | 424.7 k | 203 µs | 4.93e+03 | 203 µs | 23630 (5 × 4726) |
| `DTRU-1536-PACK_PK` | 解封装 | 776.0 k | 371 µs | 2.7e+03 | 371 µs | 12960 (5 × 2592) |
| `DTRU-2048` | 密钥生成 | 804.6 k | 384 µs | 2.6e+03 | 384 µs | 12475 (5 × 2495) |
| `DTRU-2048` | 封装 | 533.0 k | 255 µs | 3.93e+03 | 255 µs | 18935 (5 × 3787) |
| `DTRU-2048` | 解封装 | 1.02 M | 489 µs | 2.05e+03 | 489 µs | 9785 (5 × 1957) |
| `DTRU-2048-PACK_PK` | 密钥生成 | 813.9 k | 389 µs | 2.57e+03 | 389 µs | 12080 (5 × 2416) |
| `DTRU-2048-PACK_PK` | 封装 | 579.0 k | 277 µs | 3.62e+03 | 277 µs | 17530 (5 × 3506) |
| `DTRU-2048-PACK_PK` | 解封装 | 1.07 M | 511 µs | 1.96e+03 | 511 µs | 9500 (5 × 1900) |
| `DTRU-Light` | 密钥生成 | 119.3 k | 57 µs | 1.75e+04 | 57 µs | 75515 (5 × 15103) |
| `DTRU-Light` | 封装 | 97.8 k | 46.7 µs | 2.14e+04 | 46.7 µs | 93925 (5 × 18785) |
| `DTRU-Light` | 解封装 | 192.0 k | 91.7 µs | 1.09e+04 | 91.7 µs | 50485 (5 × 10097) |
| `DTRU-Prime` | 密钥生成 | 113.74 M | 54.3 ms | 18.4 | 54.2 ms | 100 (5 × 20) |
| `DTRU-Prime` | 封装 | 335.8 k | 160 µs | 6.23e+03 | 161 µs | 29900 (5 × 5980) |
| `DTRU-Prime` | 解封装 | 679.9 k | 325 µs | 3.08e+03 | 325 µs | 14870 (5 × 2974) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `DTRU-648` | 密钥生成 | 32149 | 1716 KiB | 1784 KiB |
| `DTRU-648` | 封装 | 32149 | 1684 KiB | 1808 KiB |
| `DTRU-648` | 解封装 | 32149 | 1728 KiB | 1792 KiB |
| `DTRU-648-PACK_PK` | 密钥生成 | 33557 | 1704 KiB | 1808 KiB |
| `DTRU-648-PACK_PK` | 封装 | 33557 | 1728 KiB | 1816 KiB |
| `DTRU-648-PACK_PK` | 解封装 | 33557 | 1712 KiB | 1824 KiB |
| `DTRU-768` | 密钥生成 | 30709 | 1692 KiB | 1760 KiB |
| `DTRU-768` | 封装 | 30709 | 1676 KiB | 1804 KiB |
| `DTRU-768` | 解封装 | 30709 | 1688 KiB | 1812 KiB |
| `DTRU-768-PACK_PK` | 密钥生成 | 32125 | 1712 KiB | 1816 KiB |
| `DTRU-768-PACK_PK` | 封装 | 32125 | 1724 KiB | 1788 KiB |
| `DTRU-768-PACK_PK` | 解封装 | 32125 | 1728 KiB | 1824 KiB |
| `DTRU-1024` | 密钥生成 | 32789 | 1704 KiB | 1776 KiB |
| `DTRU-1024` | 封装 | 32789 | 1716 KiB | 1784 KiB |
| `DTRU-1024` | 解封装 | 32789 | 1720 KiB | 1812 KiB |
| `DTRU-1024-PACK_PK` | 密钥生成 | 34205 | 1716 KiB | 1812 KiB |
| `DTRU-1024-PACK_PK` | 封装 | 34205 | 1744 KiB | 1812 KiB |
| `DTRU-1024-PACK_PK` | 解封装 | 34205 | 1724 KiB | 1836 KiB |
| `DTRU-1536` | 密钥生成 | 33597 | 1696 KiB | 1812 KiB |
| `DTRU-1536` | 封装 | 33597 | 1716 KiB | 1800 KiB |
| `DTRU-1536` | 解封装 | 33597 | 1728 KiB | 1804 KiB |
| `DTRU-1536-PACK_PK` | 密钥生成 | 35013 | 1700 KiB | 1812 KiB |
| `DTRU-1536-PACK_PK` | 封装 | 35013 | 1756 KiB | 1820 KiB |
| `DTRU-1536-PACK_PK` | 解封装 | 35013 | 1752 KiB | 1840 KiB |
| `DTRU-2048` | 密钥生成 | 40589 | 1724 KiB | 1804 KiB |
| `DTRU-2048` | 封装 | 40589 | 1692 KiB | 1820 KiB |
| `DTRU-2048` | 解封装 | 40589 | 1744 KiB | 1812 KiB |
| `DTRU-2048-PACK_PK` | 密钥生成 | 42005 | 1700 KiB | 1800 KiB |
| `DTRU-2048-PACK_PK` | 封装 | 42005 | 1764 KiB | 1868 KiB |
| `DTRU-2048-PACK_PK` | 解封装 | 42005 | 1776 KiB | 1844 KiB |
| `DTRU-Light` | 密钥生成 | 32317 | 1692 KiB | 1784 KiB |
| `DTRU-Light` | 封装 | 32317 | 1692 KiB | 1804 KiB |
| `DTRU-Light` | 解封装 | 32317 | 1708 KiB | 1800 KiB |
| `DTRU-Prime` | 密钥生成 | 36021 | 1700 KiB | 1796 KiB |
| `DTRU-Prime` | 封装 | 36021 | 1752 KiB | 1844 KiB |
| `DTRU-Prime` | 解封装 | 36021 | 1760 KiB | 1844 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `DTRU-648` | 972 | 1328 | 729 | 32 |
| `DTRU-648-PACK_PK` | 954 | 1310 | 729 | 32 |
| `DTRU-768` | 1152 | 1568 | 960 | 32 |
| `DTRU-768-PACK_PK` | 1130 | 1546 | 960 | 32 |
| `DTRU-1024` | 1536 | 2080 | 1280 | 32 |
| `DTRU-1024-PACK_PK` | 1506 | 2050 | 1280 | 32 |
| `DTRU-1536` | 2304 | 3136 | 1920 | 64 |
| `DTRU-1536-PACK_PK` | 2259 | 3091 | 1920 | 64 |
| `DTRU-2048` | 3072 | 3904 | 2560 | 64 |
| `DTRU-2048-PACK_PK` | 3012 | 3844 | 2560 | 64 |
| `DTRU-Light` | 640 | 864 | 512 | 32 |
| `DTRU-Prime` | 1495 | 1935 | 1359 | 32 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `DTRU-648` | 密钥生成 | 0.0% | 27% | drng 2 |
| `DTRU-648` | 封装 | 25% | 2.8% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-648` | 解封装 | 26% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-648-PACK_PK` | 密钥生成 | 0.0% | 27% | drng 2 |
| `DTRU-648-PACK_PK` | 封装 | 23% | 2.6% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-648-PACK_PK` | 解封装 | 25% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-768` | 密钥生成 | 0.0% | 24% | drng 2 |
| `DTRU-768` | 封装 | 33% | 2.3% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-768` | 解封装 | 32% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-768-PACK_PK` | 密钥生成 | 0.0% | 23% | drng 2 |
| `DTRU-768-PACK_PK` | 封装 | 31% | 2.2% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-768-PACK_PK` | 解封装 | 30% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-1024` | 密钥生成 | 0.0% | 26% | drng 2 |
| `DTRU-1024` | 封装 | 31% | 2.0% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-1024` | 解封装 | 31% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-1024-PACK_PK` | 密钥生成 | 0.0% | 26% | drng 2 |
| `DTRU-1024-PACK_PK` | 封装 | 28% | 1.8% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-1024-PACK_PK` | 解封装 | 29% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-1536` | 密钥生成 | 0.0% | 21% | drng 2 |
| `DTRU-1536` | 封装 | 33% | 1.6% | drng 1, pseudoXOF 1, pseudohash 2 |
| `DTRU-1536` | 解封装 | 30% | 0.0% | pseudoXOF 1, pseudohash 3 |
| `DTRU-1536-PACK_PK` | 密钥生成 | 0.0% | 20% | drng 2 |
| `DTRU-1536-PACK_PK` | 封装 | 30% | 1.4% | drng 1, pseudoXOF 1, pseudohash 2 |
| `DTRU-1536-PACK_PK` | 解封装 | 29% | 0.0% | pseudoXOF 1, pseudohash 3 |
| `DTRU-2048` | 密钥生成 | 0.0% | 19% | drng 2 |
| `DTRU-2048` | 封装 | 31% | 1.2% | drng 1, pseudoXOF 1, pseudohash 2 |
| `DTRU-2048` | 解封装 | 28% | 0.0% | pseudoXOF 1, pseudohash 3 |
| `DTRU-2048-PACK_PK` | 密钥生成 | 0.0% | 18% | drng 2 |
| `DTRU-2048-PACK_PK` | 封装 | 28% | 1.1% | drng 1, pseudoXOF 1, pseudohash 2 |
| `DTRU-2048-PACK_PK` | 解封装 | 27% | 0.0% | pseudoXOF 1, pseudohash 3 |
| `DTRU-Light` | 密钥生成 | 0.0% | 21% | drng 2 |
| `DTRU-Light` | 封装 | 28% | 4.7% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-Light` | 解封装 | 31% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-Prime` | 密钥生成 | 0.0% | 0.0% | drng 2 |
| `DTRU-Prime` | 封装 | 15% | 1.4% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-Prime` | 解封装 | 18% | 0.0% | pseudoXOF 1, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `DTRU-648` | KAT 日志（sha256 `552778746e9caca0…`） | `kat/kem-14/DTRU-648.log` |
| `DTRU-648` | 解封装计时 | `records/kem-14/DTRU-648__dec.json` |
| `DTRU-648` | 封装计时 | `records/kem-14/DTRU-648__enc.json` |
| `DTRU-648` | 密钥生成计时 | `records/kem-14/DTRU-648__keygen.json` |
| `DTRU-648` | 解封装哈希剖析 | `profile/kem-14/DTRU-648__dec.json` |
| `DTRU-648` | 封装哈希剖析 | `profile/kem-14/DTRU-648__enc.json` |
| `DTRU-648` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-648__keygen.json` |
| `DTRU-648-PACK_PK` | KAT 日志（sha256 `582f2b72b630b41d…`） | `kat/kem-14/DTRU-648-PACK_PK.log` |
| `DTRU-648-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-648-PACK_PK__dec.json` |
| `DTRU-648-PACK_PK` | 封装计时 | `records/kem-14/DTRU-648-PACK_PK__enc.json` |
| `DTRU-648-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-648-PACK_PK__keygen.json` |
| `DTRU-648-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-648-PACK_PK__dec.json` |
| `DTRU-648-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-648-PACK_PK__enc.json` |
| `DTRU-648-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-648-PACK_PK__keygen.json` |
| `DTRU-768` | KAT 日志（sha256 `33ae227e3d0058dc…`） | `kat/kem-14/DTRU-768.log` |
| `DTRU-768` | 解封装计时 | `records/kem-14/DTRU-768__dec.json` |
| `DTRU-768` | 封装计时 | `records/kem-14/DTRU-768__enc.json` |
| `DTRU-768` | 密钥生成计时 | `records/kem-14/DTRU-768__keygen.json` |
| `DTRU-768` | 解封装哈希剖析 | `profile/kem-14/DTRU-768__dec.json` |
| `DTRU-768` | 封装哈希剖析 | `profile/kem-14/DTRU-768__enc.json` |
| `DTRU-768` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-768__keygen.json` |
| `DTRU-768-PACK_PK` | KAT 日志（sha256 `69718c3e56b6717f…`） | `kat/kem-14/DTRU-768-PACK_PK.log` |
| `DTRU-768-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-768-PACK_PK__dec.json` |
| `DTRU-768-PACK_PK` | 封装计时 | `records/kem-14/DTRU-768-PACK_PK__enc.json` |
| `DTRU-768-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-768-PACK_PK__keygen.json` |
| `DTRU-768-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-768-PACK_PK__dec.json` |
| `DTRU-768-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-768-PACK_PK__enc.json` |
| `DTRU-768-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-768-PACK_PK__keygen.json` |
| `DTRU-1024` | KAT 日志（sha256 `eb9417bdfce79267…`） | `kat/kem-14/DTRU-1024.log` |
| `DTRU-1024` | 解封装计时 | `records/kem-14/DTRU-1024__dec.json` |
| `DTRU-1024` | 封装计时 | `records/kem-14/DTRU-1024__enc.json` |
| `DTRU-1024` | 密钥生成计时 | `records/kem-14/DTRU-1024__keygen.json` |
| `DTRU-1024` | 解封装哈希剖析 | `profile/kem-14/DTRU-1024__dec.json` |
| `DTRU-1024` | 封装哈希剖析 | `profile/kem-14/DTRU-1024__enc.json` |
| `DTRU-1024` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-1024__keygen.json` |
| `DTRU-1024-PACK_PK` | KAT 日志（sha256 `32ee7a4c59ba2e95…`） | `kat/kem-14/DTRU-1024-PACK_PK.log` |
| `DTRU-1024-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-1024-PACK_PK__dec.json` |
| `DTRU-1024-PACK_PK` | 封装计时 | `records/kem-14/DTRU-1024-PACK_PK__enc.json` |
| `DTRU-1024-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-1024-PACK_PK__keygen.json` |
| `DTRU-1024-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-1024-PACK_PK__dec.json` |
| `DTRU-1024-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-1024-PACK_PK__enc.json` |
| `DTRU-1024-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-1024-PACK_PK__keygen.json` |
| `DTRU-1536` | KAT 日志（sha256 `b77ff3ceb727427f…`） | `kat/kem-14/DTRU-1536.log` |
| `DTRU-1536` | 解封装计时 | `records/kem-14/DTRU-1536__dec.json` |
| `DTRU-1536` | 封装计时 | `records/kem-14/DTRU-1536__enc.json` |
| `DTRU-1536` | 密钥生成计时 | `records/kem-14/DTRU-1536__keygen.json` |
| `DTRU-1536` | 解封装哈希剖析 | `profile/kem-14/DTRU-1536__dec.json` |
| `DTRU-1536` | 封装哈希剖析 | `profile/kem-14/DTRU-1536__enc.json` |
| `DTRU-1536` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-1536__keygen.json` |
| `DTRU-1536-PACK_PK` | KAT 日志（sha256 `e873a3b3d85ede4b…`） | `kat/kem-14/DTRU-1536-PACK_PK.log` |
| `DTRU-1536-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-1536-PACK_PK__dec.json` |
| `DTRU-1536-PACK_PK` | 封装计时 | `records/kem-14/DTRU-1536-PACK_PK__enc.json` |
| `DTRU-1536-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-1536-PACK_PK__keygen.json` |
| `DTRU-1536-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-1536-PACK_PK__dec.json` |
| `DTRU-1536-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-1536-PACK_PK__enc.json` |
| `DTRU-1536-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-1536-PACK_PK__keygen.json` |
| `DTRU-2048` | KAT 日志（sha256 `2df070bcbe2646dc…`） | `kat/kem-14/DTRU-2048.log` |
| `DTRU-2048` | 解封装计时 | `records/kem-14/DTRU-2048__dec.json` |
| `DTRU-2048` | 封装计时 | `records/kem-14/DTRU-2048__enc.json` |
| `DTRU-2048` | 密钥生成计时 | `records/kem-14/DTRU-2048__keygen.json` |
| `DTRU-2048` | 解封装哈希剖析 | `profile/kem-14/DTRU-2048__dec.json` |
| `DTRU-2048` | 封装哈希剖析 | `profile/kem-14/DTRU-2048__enc.json` |
| `DTRU-2048` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-2048__keygen.json` |
| `DTRU-2048-PACK_PK` | KAT 日志（sha256 `8ae19931b80f6eec…`） | `kat/kem-14/DTRU-2048-PACK_PK.log` |
| `DTRU-2048-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-2048-PACK_PK__dec.json` |
| `DTRU-2048-PACK_PK` | 封装计时 | `records/kem-14/DTRU-2048-PACK_PK__enc.json` |
| `DTRU-2048-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-2048-PACK_PK__keygen.json` |
| `DTRU-2048-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-2048-PACK_PK__dec.json` |
| `DTRU-2048-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-2048-PACK_PK__enc.json` |
| `DTRU-2048-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-2048-PACK_PK__keygen.json` |
| `DTRU-Light` | KAT 日志（sha256 `8cade79c07b07816…`） | `kat/kem-14/DTRU-Light.log` |
| `DTRU-Light` | 解封装计时 | `records/kem-14/DTRU-Light__dec.json` |
| `DTRU-Light` | 封装计时 | `records/kem-14/DTRU-Light__enc.json` |
| `DTRU-Light` | 密钥生成计时 | `records/kem-14/DTRU-Light__keygen.json` |
| `DTRU-Light` | 解封装哈希剖析 | `profile/kem-14/DTRU-Light__dec.json` |
| `DTRU-Light` | 封装哈希剖析 | `profile/kem-14/DTRU-Light__enc.json` |
| `DTRU-Light` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-Light__keygen.json` |
| `DTRU-Prime` | KAT 日志（sha256 `4f58eb558d878367…`） | `kat/kem-14/DTRU-Prime.log` |
| `DTRU-Prime` | 解封装计时 | `records/kem-14/DTRU-Prime__dec.json` |
| `DTRU-Prime` | 封装计时 | `records/kem-14/DTRU-Prime__enc.json` |
| `DTRU-Prime` | 密钥生成计时 | `records/kem-14/DTRU-Prime__keygen.json` |
| `DTRU-Prime` | 解封装哈希剖析 | `profile/kem-14/DTRU-Prime__dec.json` |
| `DTRU-Prime` | 封装哈希剖析 | `profile/kem-14/DTRU-Prime__enc.json` |
| `DTRU-Prime` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-Prime__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
