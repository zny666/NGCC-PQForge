# sign-01 Aigis-Sig+：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-01` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101567126852161536.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Aigis-Sig+
- 测量的实现版本：参考实现
- 参数集：`Aigis-sig1`, `Aigis-sig2`, `Aigis-sig3`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-01/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Aigis-sig1` | 指南配置 | 通过 |
| `Aigis-sig2` | 指南配置 | 通过 |
| `Aigis-sig3` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Aigis-sig1` | 密钥生成 | 610.8 k | 292 µs | 3.43e+03 | 292 µs | 15655 (5 × 3131) |
| `Aigis-sig1` | 签名 | 10.50 M | 5.01 ms | 199 | 5.01 ms | 1005 (5 × 201) |
| `Aigis-sig1` | 验签 | 531.0 k | 254 µs | 3.94e+03 | 254 µs | 18585 (5 × 3717) |
| `Aigis-sig2` | 密钥生成 | 1.91 M | 912 µs | 1.1e+03 | 912 µs | 5235 (5 × 1047) |
| `Aigis-sig2` | 签名 | 7.97 M | 3.81 ms | 263 | 3.81 ms | 1310 (5 × 262) |
| `Aigis-sig2` | 验签 | 1.79 M | 854 µs | 1.17e+03 | 854 µs | 5750 (5 × 1150) |
| `Aigis-sig3` | 密钥生成 | 6.37 M | 3.05 ms | 328 | 3.05 ms | 1585 (5 × 317) |
| `Aigis-sig3` | 签名 | 8.89 M | 4.25 ms | 235 | 4.25 ms | 1175 (5 × 235) |
| `Aigis-sig3` | 验签 | 6.22 M | 2.97 ms | 337 | 2.97 ms | 1680 (5 × 336) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Aigis-sig1` | 密钥生成 | 47889 | 1716 KiB | 1852 KiB |
| `Aigis-sig1` | 签名 | 47889 | 1764 KiB | 1872 KiB |
| `Aigis-sig1` | 验签 | 47889 | 1752 KiB | 1880 KiB |
| `Aigis-sig2` | 密钥生成 | 48905 | 1720 KiB | 1864 KiB |
| `Aigis-sig2` | 签名 | 48905 | 1796 KiB | 1928 KiB |
| `Aigis-sig2` | 验签 | 48905 | 1788 KiB | 1920 KiB |
| `Aigis-sig3` | 密钥生成 | 48777 | 1736 KiB | 2044 KiB |
| `Aigis-sig3` | 签名 | 48777 | 1948 KiB | 2168 KiB |
| `Aigis-sig3` | 验签 | 48777 | 2052 KiB | 2164 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Aigis-sig1` | 928 | 2800 | 2015（最大值） |
| `Aigis-sig2` | 1824 | 4976 | 4533（最大值） |
| `Aigis-sig3` | 4672 | 8800 | 9134（最大值） |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；自带的 fips202.c 已编译，但从 API 无法到达。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Aigis-sig1` | 密钥生成 | 7.4% | 64% | drng 25, pseudoXOF 2 |
| `Aigis-sig1` | 签名 | 64% | 6.2% | drng 57, pseudoXOF 75, sm3hash 37 |
| `Aigis-sig1` | 验签 | 11% | 63% | drng 21, pseudoXOF 2, sm3hash 1 |
| `Aigis-sig2` | 密钥生成 | 4.4% | 73% | drng 88, pseudoXOF 2 |
| `Aigis-sig2` | 签名 | 55% | 18% | drng 90, pseudoXOF 45, sm3hash 11 |
| `Aigis-sig2` | 验签 | 5.7% | 73% | drng 80, pseudoXOF 2, sm3hash 1 |
| `Aigis-sig3` | 密钥生成 | 5.0% | 74% | drng 293, pseudoXOF 2 |
| `Aigis-sig3` | 签名 | 28% | 51% | drng 278, pseudoXOF 15, pseudohash 2 |
| `Aigis-sig3` | 验签 | 5.9% | 73% | drng 277, pseudoXOF 2, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Aigis-sig1` | KAT 日志（sha256 `7484d9731dcb0814…`） | `kat/sign-01/Aigis-sig1.log` |
| `Aigis-sig1` | 密钥生成计时 | `records/sign-01/Aigis-sig1__keygen.json` |
| `Aigis-sig1` | 签名计时 | `records/sign-01/Aigis-sig1__sign.json` |
| `Aigis-sig1` | 验签计时 | `records/sign-01/Aigis-sig1__verify.json` |
| `Aigis-sig1` | 密钥生成哈希剖析 | `profile/sign-01/Aigis-sig1__keygen.json` |
| `Aigis-sig1` | 签名哈希剖析 | `profile/sign-01/Aigis-sig1__sign.json` |
| `Aigis-sig1` | 验签哈希剖析 | `profile/sign-01/Aigis-sig1__verify.json` |
| `Aigis-sig2` | KAT 日志（sha256 `5f6bc4bb7c1ba8cc…`） | `kat/sign-01/Aigis-sig2.log` |
| `Aigis-sig2` | 密钥生成计时 | `records/sign-01/Aigis-sig2__keygen.json` |
| `Aigis-sig2` | 签名计时 | `records/sign-01/Aigis-sig2__sign.json` |
| `Aigis-sig2` | 验签计时 | `records/sign-01/Aigis-sig2__verify.json` |
| `Aigis-sig2` | 密钥生成哈希剖析 | `profile/sign-01/Aigis-sig2__keygen.json` |
| `Aigis-sig2` | 签名哈希剖析 | `profile/sign-01/Aigis-sig2__sign.json` |
| `Aigis-sig2` | 验签哈希剖析 | `profile/sign-01/Aigis-sig2__verify.json` |
| `Aigis-sig3` | KAT 日志（sha256 `e166474a95effefa…`） | `kat/sign-01/Aigis-sig3.log` |
| `Aigis-sig3` | 密钥生成计时 | `records/sign-01/Aigis-sig3__keygen.json` |
| `Aigis-sig3` | 签名计时 | `records/sign-01/Aigis-sig3__sign.json` |
| `Aigis-sig3` | 验签计时 | `records/sign-01/Aigis-sig3__verify.json` |
| `Aigis-sig3` | 密钥生成哈希剖析 | `profile/sign-01/Aigis-sig3__keygen.json` |
| `Aigis-sig3` | 签名哈希剖析 | `profile/sign-01/Aigis-sig3__sign.json` |
| `Aigis-sig3` | 验签哈希剖析 | `profile/sign-01/Aigis-sig3__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
