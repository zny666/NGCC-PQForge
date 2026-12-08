# kem-40 YuanYang.KEM：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-40` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560890442207232.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：YuanYang.KEM
- 实测实现版本：参考实现
- 参数集：`yuanyang-512`, `yuanyang-1024`, `yuanyang-2048`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-40/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `yuanyang-512` | 指南 | PASS |
| `yuanyang-1024` | 指南 | PASS |
| `yuanyang-2048` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 505.6 k | 242 µs | 4.14e+03 | 242 µs | 16905 (5 × 3381) |
| `yuanyang-512` | 封装 | 288.3 k | 138 µs | 7.26e+03 | 138 µs | 34725 (5 × 6945) |
| `yuanyang-512` | 解封装 | 433.4 k | 207 µs | 4.83e+03 | 207 µs | 23490 (5 × 4698) |
| `yuanyang-1024` | 密钥生成 | 1.07 M | 509 µs | 1.96e+03 | 509 µs | 8990 (5 × 1798) |
| `yuanyang-1024` | 封装 | 495.2 k | 237 µs | 4.23e+03 | 235 µs | 20480 (5 × 4096) |
| `yuanyang-1024` | 解封装 | 808.6 k | 386 µs | 2.59e+03 | 386 µs | 12740 (5 × 2548) |
| `yuanyang-2048` | 密钥生成 | 2.06 M | 984 µs | 1.02e+03 | 984 µs | 4375 (5 × 875) |
| `yuanyang-2048` | 封装 | 991.5 k | 474 µs | 2.11e+03 | 474 µs | 10450 (5 × 2090) |
| `yuanyang-2048` | 解封装 | 1.68 M | 801 µs | 1.25e+03 | 801 µs | 6135 (5 × 1227) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 48461 | 2040 KiB | 2296 KiB |
| `yuanyang-512` | 封装 | 48461 | 2244 KiB | 2308 KiB |
| `yuanyang-512` | 解封装 | 48461 | 2228 KiB | 2348 KiB |
| `yuanyang-1024` | 密钥生成 | 53077 | 2036 KiB | 2320 KiB |
| `yuanyang-1024` | 封装 | 53077 | 2260 KiB | 2324 KiB |
| `yuanyang-1024` | 解封装 | 53077 | 2248 KiB | 2360 KiB |
| `yuanyang-2048` | 密钥生成 | 61945 | 2052 KiB | 2380 KiB |
| `yuanyang-2048` | 封装 | 61945 | 2288 KiB | 2356 KiB |
| `yuanyang-2048` | 解封装 | 61945 | 2320 KiB | 2388 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `yuanyang-512` | 736 | 1536 | 656 | 16 |
| `yuanyang-1024` | 1568 | 3168 | 1344 | 32 |
| `yuanyang-2048` | 3328 | 6528 | 2880 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 8.1% | 23% | drng 2.35, pseudohash 1 |
| `yuanyang-512` | 封装 | 42% | 21% | drng 3, pseudohash 4 |
| `yuanyang-512` | 解封装 | 21% | 13% | drng 2, pseudohash 4 |
| `yuanyang-1024` | 密钥生成 | 7.2% | 19% | drng 4, pseudohash 1 |
| `yuanyang-1024` | 封装 | 38% | 22% | drng 4, pseudohash 4 |
| `yuanyang-1024` | 解封装 | 15% | 13% | drng 3, pseudohash 4 |
| `yuanyang-2048` | 密钥生成 | 7.5% | 17% | drng 6.79, pseudohash 1 |
| `yuanyang-2048` | 封装 | 34% | 21% | drng 6, pseudohash 4 |
| `yuanyang-2048` | 解封装 | 12% | 12% | drng 5, pseudohash 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `yuanyang-512` | KAT 日志（sha256 `57521d656ee2765d…`） | `kat/kem-40/yuanyang-512.log` |
| `yuanyang-512` | 解封装计时 | `records/kem-40/yuanyang-512__dec.json` |
| `yuanyang-512` | 封装计时 | `records/kem-40/yuanyang-512__enc.json` |
| `yuanyang-512` | 密钥生成计时 | `records/kem-40/yuanyang-512__keygen.json` |
| `yuanyang-512` | 解封装哈希剖析 | `profile/kem-40/yuanyang-512__dec.json` |
| `yuanyang-512` | 封装哈希剖析 | `profile/kem-40/yuanyang-512__enc.json` |
| `yuanyang-512` | 密钥生成哈希剖析 | `profile/kem-40/yuanyang-512__keygen.json` |
| `yuanyang-1024` | KAT 日志（sha256 `c2901c070c99f13e…`） | `kat/kem-40/yuanyang-1024.log` |
| `yuanyang-1024` | 解封装计时 | `records/kem-40/yuanyang-1024__dec.json` |
| `yuanyang-1024` | 封装计时 | `records/kem-40/yuanyang-1024__enc.json` |
| `yuanyang-1024` | 密钥生成计时 | `records/kem-40/yuanyang-1024__keygen.json` |
| `yuanyang-1024` | 解封装哈希剖析 | `profile/kem-40/yuanyang-1024__dec.json` |
| `yuanyang-1024` | 封装哈希剖析 | `profile/kem-40/yuanyang-1024__enc.json` |
| `yuanyang-1024` | 密钥生成哈希剖析 | `profile/kem-40/yuanyang-1024__keygen.json` |
| `yuanyang-2048` | KAT 日志（sha256 `a6f936079f75c299…`） | `kat/kem-40/yuanyang-2048.log` |
| `yuanyang-2048` | 解封装计时 | `records/kem-40/yuanyang-2048__dec.json` |
| `yuanyang-2048` | 封装计时 | `records/kem-40/yuanyang-2048__enc.json` |
| `yuanyang-2048` | 密钥生成计时 | `records/kem-40/yuanyang-2048__keygen.json` |
| `yuanyang-2048` | 解封装哈希剖析 | `profile/kem-40/yuanyang-2048__dec.json` |
| `yuanyang-2048` | 封装哈希剖析 | `profile/kem-40/yuanyang-2048__enc.json` |
| `yuanyang-2048` | 密钥生成哈希剖析 | `profile/kem-40/yuanyang-2048__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
