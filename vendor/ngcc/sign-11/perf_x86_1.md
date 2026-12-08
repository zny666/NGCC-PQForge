# sign-11 FlexTree：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-11` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077587857408.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：FlexTree
- 测量的实现版本：参考实现
- 参数集：`Flextree-160f`, `Flextree-160s`, `Flextree-256f`, `Flextree-256s`, `Flextree-384f`, `Flextree-384s`, `Flextree-512f`, `Flextree-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-11/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Flextree-160f` | 指南配置 | 通过 |
| `Flextree-160s` | 指南配置 | 通过 |
| `Flextree-256f` | 指南配置 | 通过 |
| `Flextree-256s` | 指南配置 | 通过 |
| `Flextree-384f` | 指南配置 | 通过 |
| `Flextree-384s` | 指南配置 | 通过 |
| `Flextree-512f` | 指南配置 | 通过 |
| `Flextree-512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Flextree-160f` | 密钥生成 | 14.52 M | 6.94 ms | 144 | 6.93 ms | 720 (5 × 144) |
| `Flextree-160f` | 签名 | 563.57 M | 271 ms | 3.7 | 269 ms | 100 (5 × 20) |
| `Flextree-160f` | 验签 | 15.46 M | 7.38 ms | 135 | 7.38 ms | 680 (5 × 136) |
| `Flextree-160s` | 密钥生成 | 593.29 M | 285 ms | 3.51 | 283 ms | 100 (5 × 20) |
| `Flextree-160s` | 签名 | 8.29 G | 3.98 s | 0.251 | 3.98 s | 100 (5 × 20) |
| `Flextree-160s` | 验签 | 21.34 M | 10.2 ms | 98.1 | 10.2 ms | 485 (5 × 97) |
| `Flextree-256f` | 密钥生成 | 46.80 M | 22.3 ms | 44.7 | 22.3 ms | 225 (5 × 45) |
| `Flextree-256f` | 签名 | 975.63 M | 467 ms | 2.14 | 466 ms | 100 (5 × 20) |
| `Flextree-256f` | 验签 | 25.49 M | 12.2 ms | 82.1 | 12.2 ms | 410 (5 × 82) |
| `Flextree-256s` | 密钥生成 | 488.82 M | 235 ms | 4.26 | 233 ms | 100 (5 × 20) |
| `Flextree-256s` | 签名 | 9.24 G | 4.43 s | 0.226 | 4.43 s | 100 (5 × 20) |
| `Flextree-256s` | 验签 | 39.41 M | 18.8 ms | 53.1 | 18.8 ms | 265 (5 × 53) |
| `Flextree-384f` | 密钥生成 | 652.08 M | 313 ms | 3.2 | 312 ms | 100 (5 × 20) |
| `Flextree-384f` | 签名 | 12.33 G | 5.91 s | 0.169 | 5.91 s | 100 (5 × 20) |
| `Flextree-384f` | 验签 | 125.64 M | 60 ms | 16.7 | 60 ms | 100 (5 × 20) |
| `Flextree-384s` | 密钥生成 | 3.27 G | 1.57 s | 0.638 | 1.57 s | 100 (5 × 20) |
| `Flextree-384s` | 签名 | 44.66 G | 21.4 s | 0.0467 | 21.4 s | 40 (5 × 8) |
| `Flextree-384s` | 验签 | 53.95 M | 25.8 ms | 38.8 | 25.8 ms | 195 (5 × 39) |
| `Flextree-512f` | 密钥生成 | 1.76 G | 845 ms | 1.18 | 847 ms | 100 (5 × 20) |
| `Flextree-512f` | 签名 | 24.80 G | 11.9 s | 0.0841 | 11.9 s | 75 (5 × 15) |
| `Flextree-512f` | 验签 | 158.24 M | 75.6 ms | 13.2 | 75.6 ms | 100 (5 × 20) |
| `Flextree-512s` | 密钥生成 | 6.99 G | 3.34 s | 0.299 | 3.34 s | 100 (5 × 20) |
| `Flextree-512s` | 签名 | 84.54 G | 40.5 s | 0.0247 | 40.6 s | 20 (5 × 4) |
| `Flextree-512s` | 验签 | 117.82 M | 56.3 ms | 17.8 | 56.3 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Flextree-160f` | 密钥生成 | 3183557 | 1776 KiB | 1924 KiB |
| `Flextree-160f` | 签名 | 3183557 | 1824 KiB | 5048 KiB |
| `Flextree-160f` | 验签 | 3183557 | 4804 KiB | 4880 KiB |
| `Flextree-160s` | 密钥生成 | 1824077 | 1764 KiB | 1892 KiB |
| `Flextree-160s` | 签名 | 1824077 | 1804 KiB | 5192 KiB |
| `Flextree-160s` | 验签 | 1824077 | 3468 KiB | 4948 KiB |
| `Flextree-256f` | 密钥生成 | 3125621 | 1828 KiB | 1960 KiB |
| `Flextree-256f` | 签名 | 3125621 | 1832 KiB | 5924 KiB |
| `Flextree-256f` | 验签 | 3125621 | 4776 KiB | 5560 KiB |
| `Flextree-256s` | 密钥生成 | 14750069 | 1804 KiB | 1880 KiB |
| `Flextree-256s` | 签名 | 14750069 | 1816 KiB | 17564 KiB |
| `Flextree-256s` | 验签 | 14750069 | 8820 KiB | 13708 KiB |
| `Flextree-384f` | 密钥生成 | 5295637 | 1832 KiB | 1968 KiB |
| `Flextree-384f` | 签名 | 5295637 | 1880 KiB | 13756 KiB |
| `Flextree-384f` | 验签 | 5295637 | 6904 KiB | 13464 KiB |
| `Flextree-384s` | 密钥生成 | 4422389 | 1816 KiB | 1968 KiB |
| `Flextree-384s` | 签名 | 4422389 | 1856 KiB | 29644 KiB |
| `Flextree-384s` | 验签 | 4422389 | 6008 KiB | 29364 KiB |
| `Flextree-512f` | 密钥生成 | 8129405 | 1904 KiB | 2000 KiB |
| `Flextree-512f` | 签名 | 8129405 | 1916 KiB | 32580 KiB |
| `Flextree-512f` | 验签 | 8129405 | 9700 KiB | 32312 KiB |
| `Flextree-512s` | 密钥生成 | 7445541 | 1864 KiB | 2036 KiB |
| `Flextree-512s` | 签名 | 7445541 | 1940 KiB | 62672 KiB |
| `Flextree-512s` | 验签 | 7445541 | 8940 KiB | 62456 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Flextree-160f` | 40 | 80 | 18672 |
| `Flextree-160s` | 40 | 80 | 9580 |
| `Flextree-256f` | 64 | 128 | 46856 |
| `Flextree-256s` | 64 | 128 | 25420 |
| `Flextree-384f` | 96 | 192 | 73396 |
| `Flextree-384s` | 96 | 192 | 60180 |
| `Flextree-512f` | 128 | 256 | 117296 |
| `Flextree-512s` | 128 | 256 | 94948 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Flextree-160f` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 5.07e+03 |
| `Flextree-160f` | 签名 | 92% | 0.0% | drng 1, pseudoXOF 1.63e+03, sm3hash 1.84e+05 |
| `Flextree-160f` | 验签 | 98% | 0.0% | pseudoXOF 2, sm3hash 5.34e+03 |
| `Flextree-160s` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 2.09e+05 |
| `Flextree-160s` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 2.33, sm3hash 2.94e+06 |
| `Flextree-160s` | 验签 | 98% | 0.0% | pseudoXOF 2, sm3hash 7.49e+03 |
| `Flextree-256f` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 1.63e+04 |
| `Flextree-256f` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 13.7, sm3hash 3.3e+05 |
| `Flextree-256f` | 验签 | 98% | 0.0% | pseudoXOF 2, sm3hash 8.53e+03 |
| `Flextree-256s` | 密钥生成 | 98% | 0.0% | drng 1, sm3hash 1.72e+05 |
| `Flextree-256s` | 签名 | 98% | 0.0% | drng 1, pseudoXOF 2, sm3hash 3.21e+06 |
| `Flextree-256s` | 验签 | 98% | 0.0% | pseudoXOF 2, sm3hash 1.36e+04 |
| `Flextree-384f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 7.74e+04 |
| `Flextree-384f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 1.46e+06 |
| `Flextree-384f` | 验签 | 99% | 0.0% | pseudoXOF 1.47e+04 |
| `Flextree-384s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 3.86e+05 |
| `Flextree-384s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 5.34e+06 |
| `Flextree-384s` | 验签 | 98% | 0.0% | pseudoXOF 6.18e+03 |
| `Flextree-512f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 2.08e+05 |
| `Flextree-512f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 2.85e+06 |
| `Flextree-512f` | 验签 | 98% | 0.0% | pseudoXOF 1.81e+04 |
| `Flextree-512s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 8.28e+05 |
| `Flextree-512s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 9.81e+06 |
| `Flextree-512s` | 验签 | 97% | 0.0% | pseudoXOF 1.33e+04 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Flextree-160f` | KAT 日志（sha256 `74f0d60b6353c8f5…`） | `kat/sign-11/Flextree-160f.log` |
| `Flextree-160f` | 密钥生成计时 | `records/sign-11/Flextree-160f__keygen.json` |
| `Flextree-160f` | 签名计时 | `records/sign-11/Flextree-160f__sign.json` |
| `Flextree-160f` | 验签计时 | `records/sign-11/Flextree-160f__verify.json` |
| `Flextree-160f` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-160f__keygen.json` |
| `Flextree-160f` | 签名哈希剖析 | `profile/sign-11/Flextree-160f__sign.json` |
| `Flextree-160f` | 验签哈希剖析 | `profile/sign-11/Flextree-160f__verify.json` |
| `Flextree-160s` | KAT 日志（sha256 `075d9be10b6ad44a…`） | `kat/sign-11/Flextree-160s.log` |
| `Flextree-160s` | 密钥生成计时 | `records/sign-11/Flextree-160s__keygen.json` |
| `Flextree-160s` | 签名计时 | `records/sign-11/Flextree-160s__sign.json` |
| `Flextree-160s` | 验签计时 | `records/sign-11/Flextree-160s__verify.json` |
| `Flextree-160s` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-160s__keygen.json` |
| `Flextree-160s` | 签名哈希剖析 | `profile/sign-11/Flextree-160s__sign.json` |
| `Flextree-160s` | 验签哈希剖析 | `profile/sign-11/Flextree-160s__verify.json` |
| `Flextree-256f` | KAT 日志（sha256 `dd1de7295db23c34…`） | `kat/sign-11/Flextree-256f.log` |
| `Flextree-256f` | 密钥生成计时 | `records/sign-11/Flextree-256f__keygen.json` |
| `Flextree-256f` | 签名计时 | `records/sign-11/Flextree-256f__sign.json` |
| `Flextree-256f` | 验签计时 | `records/sign-11/Flextree-256f__verify.json` |
| `Flextree-256f` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-256f__keygen.json` |
| `Flextree-256f` | 签名哈希剖析 | `profile/sign-11/Flextree-256f__sign.json` |
| `Flextree-256f` | 验签哈希剖析 | `profile/sign-11/Flextree-256f__verify.json` |
| `Flextree-256s` | KAT 日志（sha256 `4a18b4c686843e97…`） | `kat/sign-11/Flextree-256s.log` |
| `Flextree-256s` | 密钥生成计时 | `records/sign-11/Flextree-256s__keygen.json` |
| `Flextree-256s` | 签名计时 | `records/sign-11/Flextree-256s__sign.json` |
| `Flextree-256s` | 验签计时 | `records/sign-11/Flextree-256s__verify.json` |
| `Flextree-256s` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-256s__keygen.json` |
| `Flextree-256s` | 签名哈希剖析 | `profile/sign-11/Flextree-256s__sign.json` |
| `Flextree-256s` | 验签哈希剖析 | `profile/sign-11/Flextree-256s__verify.json` |
| `Flextree-384f` | KAT 日志（sha256 `c9f93062f7987bc1…`） | `kat/sign-11/Flextree-384f.log` |
| `Flextree-384f` | 密钥生成计时 | `records/sign-11/Flextree-384f__keygen.json` |
| `Flextree-384f` | 签名计时 | `records/sign-11/Flextree-384f__sign.json` |
| `Flextree-384f` | 验签计时 | `records/sign-11/Flextree-384f__verify.json` |
| `Flextree-384f` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-384f__keygen.json` |
| `Flextree-384f` | 签名哈希剖析 | `profile/sign-11/Flextree-384f__sign.json` |
| `Flextree-384f` | 验签哈希剖析 | `profile/sign-11/Flextree-384f__verify.json` |
| `Flextree-384s` | KAT 日志（sha256 `334b3de3f505f797…`） | `kat/sign-11/Flextree-384s.log` |
| `Flextree-384s` | 密钥生成计时 | `records/sign-11/Flextree-384s__keygen.json` |
| `Flextree-384s` | 签名计时 | `records/sign-11/Flextree-384s__sign.json` |
| `Flextree-384s` | 验签计时 | `records/sign-11/Flextree-384s__verify.json` |
| `Flextree-384s` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-384s__keygen.json` |
| `Flextree-384s` | 签名哈希剖析 | `profile/sign-11/Flextree-384s__sign.json` |
| `Flextree-384s` | 验签哈希剖析 | `profile/sign-11/Flextree-384s__verify.json` |
| `Flextree-512f` | KAT 日志（sha256 `c53d3ae276ac4309…`） | `kat/sign-11/Flextree-512f.log` |
| `Flextree-512f` | 密钥生成计时 | `records/sign-11/Flextree-512f__keygen.json` |
| `Flextree-512f` | 签名计时 | `records/sign-11/Flextree-512f__sign.json` |
| `Flextree-512f` | 验签计时 | `records/sign-11/Flextree-512f__verify.json` |
| `Flextree-512f` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-512f__keygen.json` |
| `Flextree-512f` | 签名哈希剖析 | `profile/sign-11/Flextree-512f__sign.json` |
| `Flextree-512f` | 验签哈希剖析 | `profile/sign-11/Flextree-512f__verify.json` |
| `Flextree-512s` | KAT 日志（sha256 `22debfad129b65e3…`） | `kat/sign-11/Flextree-512s.log` |
| `Flextree-512s` | 密钥生成计时 | `records/sign-11/Flextree-512s__keygen.json` |
| `Flextree-512s` | 签名计时 | `records/sign-11/Flextree-512s__sign.json` |
| `Flextree-512s` | 验签计时 | `records/sign-11/Flextree-512s__verify.json` |
| `Flextree-512s` | 密钥生成哈希剖析 | `profile/sign-11/Flextree-512s__keygen.json` |
| `Flextree-512s` | 签名哈希剖析 | `profile/sign-11/Flextree-512s__sign.json` |
| `Flextree-512s` | 验签哈希剖析 | `profile/sign-11/Flextree-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
