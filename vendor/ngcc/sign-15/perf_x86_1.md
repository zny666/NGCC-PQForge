# sign-15 MORNING-ATLAS：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-15` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561078120534016.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：MORNING-ATLAS
- 测量的实现版本：参考实现
- 参数集：`lwrdsa128`, `lwrdsa192`, `lwrdsa256`, `lwrdsa512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-15/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `lwrdsa128` | 测试框架默认配置 | 溢出 [1] |
| `lwrdsa192` | 测试框架默认配置 | 溢出 [1] |
| `lwrdsa256` | 测试框架默认配置 | 溢出 [1] |
| `lwrdsa512` | 测试框架默认配置 | 溢出 [1] |

[1] 溢出：sig_sign 返回并写出的签名比声明的最大 sn 长度最多多 64 字节（已确认问题 sign-15-1，堆越界泄露）；计时使用 4 KiB 保护缓冲区并记录超出长度。此外，sig_verify 首次接受合法签名，后续调用却拒绝完全相同且未修改的输入。因此验签耗时对应判定不一致的调用（每条记录以 verify_rejections 计数）。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `lwrdsa128` | 密钥生成 | 2.78 M | 1.33 ms | 753 | 1.33 ms | 3620 (5 × 724) |
| `lwrdsa128` | 签名 | 3.89 M | 1.86 ms | 538 | 1.86 ms | 2690 (5 × 538) |
| `lwrdsa128` | 验签 | 2.88 M | 1.38 ms | 726 | 1.38 ms | 3605 (5 × 721) |
| `lwrdsa192` | 密钥生成 | 6.61 M | 3.16 ms | 317 | 3.16 ms | 1545 (5 × 309) |
| `lwrdsa192` | 签名 | 8.80 M | 4.21 ms | 238 | 4.21 ms | 945 (5 × 189) |
| `lwrdsa192` | 验签 | 6.81 M | 3.25 ms | 307 | 3.26 ms | 1540 (5 × 308) |
| `lwrdsa256` | 密钥生成 | 4.23 M | 2.02 ms | 495 | 2.02 ms | 2420 (5 × 484) |
| `lwrdsa256` | 签名 | 12.39 M | 5.92 ms | 169 | 5.91 ms | 1080 (5 × 216) |
| `lwrdsa256` | 验签 | 4.44 M | 2.12 ms | 472 | 2.12 ms | 2330 (5 × 466) |
| `lwrdsa512` | 密钥生成 | 12.34 M | 5.9 ms | 169 | 5.9 ms | 835 (5 × 167) |
| `lwrdsa512` | 签名 | 43.40 M | 20.7 ms | 48.2 | 20.8 ms | 445 (5 × 89) |
| `lwrdsa512` | 验签 | 12.96 M | 6.19 ms | 161 | 6.2 ms | 810 (5 × 162) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `lwrdsa128` | 密钥生成 | – | 1708 KiB | 1824 KiB |
| `lwrdsa128` | 签名 | – | 1752 KiB | 1980 KiB |
| `lwrdsa128` | 验签 | – | 1812 KiB | 1908 KiB |
| `lwrdsa192` | 密钥生成 | – | 1724 KiB | 1896 KiB |
| `lwrdsa192` | 签名 | – | 1804 KiB | 2000 KiB |
| `lwrdsa192` | 验签 | – | 1880 KiB | 1948 KiB |
| `lwrdsa256` | 密钥生成 | – | 1712 KiB | 1920 KiB |
| `lwrdsa256` | 签名 | – | 1824 KiB | 2000 KiB |
| `lwrdsa256` | 验签 | – | 1916 KiB | 2012 KiB |
| `lwrdsa512` | 密钥生成 | – | 1716 KiB | 2060 KiB |
| `lwrdsa512` | 签名 | – | 1964 KiB | 2260 KiB |
| `lwrdsa512` | 验签 | – | 2152 KiB | 2220 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `lwrdsa128` | 1328 | 2128 | 2081 |
| `lwrdsa192` | 2112 | 3152 | 3365 |
| `lwrdsa256` | 2848 | 4016 | 4656 |
| `lwrdsa512` | 6688 | 7920 | 10081 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `lwrdsa128` | 密钥生成 | 83% | 0.2% | drng 1, pseudoXOF 62 |
| `lwrdsa128` | 签名 | 70% | 0.0% | pseudoXOF 62 |
| `lwrdsa128` | 验签 | 81% | 0.0% | pseudoXOF 57 |
| `lwrdsa192` | 密钥生成 | 83% | 0.1% | drng 1, pseudoXOF 142 |
| `lwrdsa192` | 签名 | 71% | 0.0% | pseudoXOF 143 |
| `lwrdsa192` | 验签 | 82% | 0.0% | pseudoXOF 134 |
| `lwrdsa256` | 密钥生成 | 61% | 0.1% | drng 1, pseudoXOF 72 |
| `lwrdsa256` | 签名 | 35% | 0.0% | pseudoXOF 81 |
| `lwrdsa256` | 验签 | 58% | 0.0% | pseudoXOF 59 |
| `lwrdsa512` | 密钥生成 | 58% | 0.0% | drng 1, pseudoXOF 86 |
| `lwrdsa512` | 签名 | 46% | 0.0% | pseudoXOF 227 |
| `lwrdsa512` | 验签 | 55% | 0.0% | pseudoXOF 59 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `lwrdsa128` | KAT 日志（sha256 `702480bc43313e49…`） | `kat/sign-15/lwrdsa128.log` |
| `lwrdsa128` | 密钥生成计时 | `records/sign-15/lwrdsa128__keygen.json` |
| `lwrdsa128` | 签名计时 | `records/sign-15/lwrdsa128__sign.json` |
| `lwrdsa128` | 验签计时 | `records/sign-15/lwrdsa128__verify.json` |
| `lwrdsa128` | 密钥生成哈希剖析 | `profile/sign-15/lwrdsa128__keygen.json` |
| `lwrdsa128` | 签名哈希剖析 | `profile/sign-15/lwrdsa128__sign.json` |
| `lwrdsa128` | 验签哈希剖析 | `profile/sign-15/lwrdsa128__verify.json` |
| `lwrdsa192` | KAT 日志（sha256 `ebe44b51dc5aa3cc…`） | `kat/sign-15/lwrdsa192.log` |
| `lwrdsa192` | 密钥生成计时 | `records/sign-15/lwrdsa192__keygen.json` |
| `lwrdsa192` | 签名计时 | `records/sign-15/lwrdsa192__sign.json` |
| `lwrdsa192` | 验签计时 | `records/sign-15/lwrdsa192__verify.json` |
| `lwrdsa192` | 密钥生成哈希剖析 | `profile/sign-15/lwrdsa192__keygen.json` |
| `lwrdsa192` | 签名哈希剖析 | `profile/sign-15/lwrdsa192__sign.json` |
| `lwrdsa192` | 验签哈希剖析 | `profile/sign-15/lwrdsa192__verify.json` |
| `lwrdsa256` | KAT 日志（sha256 `426000e406d37405…`） | `kat/sign-15/lwrdsa256.log` |
| `lwrdsa256` | 密钥生成计时 | `records/sign-15/lwrdsa256__keygen.json` |
| `lwrdsa256` | 签名计时 | `records/sign-15/lwrdsa256__sign.json` |
| `lwrdsa256` | 验签计时 | `records/sign-15/lwrdsa256__verify.json` |
| `lwrdsa256` | 密钥生成哈希剖析 | `profile/sign-15/lwrdsa256__keygen.json` |
| `lwrdsa256` | 签名哈希剖析 | `profile/sign-15/lwrdsa256__sign.json` |
| `lwrdsa256` | 验签哈希剖析 | `profile/sign-15/lwrdsa256__verify.json` |
| `lwrdsa512` | KAT 日志（sha256 `9aef369292d1cd22…`） | `kat/sign-15/lwrdsa512.log` |
| `lwrdsa512` | 密钥生成计时 | `records/sign-15/lwrdsa512__keygen.json` |
| `lwrdsa512` | 签名计时 | `records/sign-15/lwrdsa512__sign.json` |
| `lwrdsa512` | 验签计时 | `records/sign-15/lwrdsa512__verify.json` |
| `lwrdsa512` | 密钥生成哈希剖析 | `profile/sign-15/lwrdsa512__keygen.json` |
| `lwrdsa512` | 签名哈希剖析 | `profile/sign-15/lwrdsa512__sign.json` |
| `lwrdsa512` | 验签哈希剖析 | `profile/sign-15/lwrdsa512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
