# sign-34 YuanYang.DSA：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-34` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561114459983872.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：YuanYang.DSA
- 测量的实现版本：参考实现
- 参数集：`yuanyang-512`, `yuanyang-1024`, `yuanyang-2048`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-34/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `yuanyang-512` | 指南配置 | 通过 |
| `yuanyang-1024` | 指南配置 | 通过 |
| `yuanyang-2048` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 17.05 M | 8.16 ms | 122 | 8.16 ms | 890 (5 × 178) |
| `yuanyang-512` | 签名 | 9.00 M | 4.3 ms | 233 | 4.3 ms | 880 (5 × 176) |
| `yuanyang-512` | 验签 | 210.7 k | 101 µs | 9.93e+03 | 101 µs | 41315 (5 × 8263) |
| `yuanyang-1024` | 密钥生成 | 19.76 M | 9.46 ms | 106 | 9.46 ms | 530 (5 × 106) |
| `yuanyang-1024` | 签名 | 14.65 M | 7 ms | 143 | 7 ms | 755 (5 × 151) |
| `yuanyang-1024` | 验签 | 461.1 k | 220 µs | 4.54e+03 | 220 µs | 19735 (5 × 3947) |
| `yuanyang-2048` | 密钥生成 | 88.03 M | 42.6 ms | 23.5 | 42.6 ms | 130 (5 × 26) |
| `yuanyang-2048` | 签名 | 46.36 M | 22.2 ms | 45.1 | 22.2 ms | 145 (5 × 29) |
| `yuanyang-2048` | 验签 | 1.02 M | 487 µs | 2.05e+03 | 487 µs | 9460 (5 × 1892) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 170949 | 2128 KiB | 3744 KiB |
| `yuanyang-512` | 签名 | 170949 | 2804 KiB | 2828 KiB |
| `yuanyang-512` | 验签 | 170949 | 2752 KiB | 2752 KiB |
| `yuanyang-1024` | 密钥生成 | 225029 | 2224 KiB | 3996 KiB |
| `yuanyang-1024` | 签名 | 225029 | 3060 KiB | 3156 KiB |
| `yuanyang-1024` | 验签 | 225029 | 3164 KiB | 3164 KiB |
| `yuanyang-2048` | 密钥生成 | 346213 | 2252 KiB | 6496 KiB |
| `yuanyang-2048` | 签名 | 346213 | 3500 KiB | 5796 KiB |
| `yuanyang-2048` | 验签 | 346213 | 3824 KiB | 5632 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `yuanyang-512` | 738 | 15584 | 561 |
| `yuanyang-1024` | 1570 | 31264 | 1150 |
| `yuanyang-2048` | 3330 | 62720 | 2364 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 0.0% | 24% | drng 83.4 |
| `yuanyang-512` | 签名 | 1.9% | 38% | drng 67.9, pseudoXOF 1.44, sm3hash 1 |
| `yuanyang-512` | 验签 | 59% | 0.0% | pseudoXOF 1, sm3hash 1 |
| `yuanyang-1024` | 密钥生成 | 0.0% | 4.2% | drng 16.5 |
| `yuanyang-1024` | 签名 | 1.8% | 36% | drng 105, pseudoXOF 1.05, sm3hash 1 |
| `yuanyang-1024` | 验签 | 54% | 0.0% | pseudoXOF 1, sm3hash 1 |
| `yuanyang-2048` | 密钥生成 | 0.0% | 19% | drng 347 |
| `yuanyang-2048` | 签名 | 1.7% | 38% | drng 359, pseudoXOF 1.79, sm3hash 1 |
| `yuanyang-2048` | 验签 | 49% | 0.0% | pseudoXOF 1, sm3hash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `yuanyang-512` | KAT 日志（sha256 `15822bfdeb307ec0…`） | `kat/sign-34/yuanyang-512.log` |
| `yuanyang-512` | 密钥生成计时 | `records/sign-34/yuanyang-512__keygen.json` |
| `yuanyang-512` | 签名计时 | `records/sign-34/yuanyang-512__sign.json` |
| `yuanyang-512` | 验签计时 | `records/sign-34/yuanyang-512__verify.json` |
| `yuanyang-512` | 密钥生成哈希剖析 | `profile/sign-34/yuanyang-512__keygen.json` |
| `yuanyang-512` | 签名哈希剖析 | `profile/sign-34/yuanyang-512__sign.json` |
| `yuanyang-512` | 验签哈希剖析 | `profile/sign-34/yuanyang-512__verify.json` |
| `yuanyang-1024` | KAT 日志（sha256 `ea6fde6f2d953858…`） | `kat/sign-34/yuanyang-1024.log` |
| `yuanyang-1024` | 密钥生成计时 | `records/sign-34/yuanyang-1024__keygen.json` |
| `yuanyang-1024` | 签名计时 | `records/sign-34/yuanyang-1024__sign.json` |
| `yuanyang-1024` | 验签计时 | `records/sign-34/yuanyang-1024__verify.json` |
| `yuanyang-1024` | 密钥生成哈希剖析 | `profile/sign-34/yuanyang-1024__keygen.json` |
| `yuanyang-1024` | 签名哈希剖析 | `profile/sign-34/yuanyang-1024__sign.json` |
| `yuanyang-1024` | 验签哈希剖析 | `profile/sign-34/yuanyang-1024__verify.json` |
| `yuanyang-2048` | KAT 日志（sha256 `ca6fec2b6085bb9f…`） | `kat/sign-34/yuanyang-2048.log` |
| `yuanyang-2048` | 密钥生成计时 | `records/sign-34/yuanyang-2048__keygen.json` |
| `yuanyang-2048` | 签名计时 | `records/sign-34/yuanyang-2048__sign.json` |
| `yuanyang-2048` | 验签计时 | `records/sign-34/yuanyang-2048__verify.json` |
| `yuanyang-2048` | 密钥生成哈希剖析 | `profile/sign-34/yuanyang-2048__keygen.json` |
| `yuanyang-2048` | 签名哈希剖析 | `profile/sign-34/yuanyang-2048__sign.json` |
| `yuanyang-2048` | 验签哈希剖析 | `profile/sign-34/yuanyang-2048__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
