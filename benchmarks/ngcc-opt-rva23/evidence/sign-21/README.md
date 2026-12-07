# ReSolveD-ɑ（sign-21）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-21/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- ReSolveD 的 PRG（prg.c）按 csp 选模式：160/256 用 **AES-CTR**（参考 enc.c 软 AES：aes_sbox[256] 查表 + sub_bytes/shift_row/mix_column 逐轮）；384 用 Rijndael-256（256 位分组）、512 用 SHACAL2（SHA-256 基）。
- **zvkned 硬件 AES**（`asm/aes.S` `pqf_aes_enc_block`）：参考 aes_encrypt 标准结构（ARK0 + 中间轮 SB/SR/MC/ARK + 末轮 SB/SR/ARK）对应 zvkned `vaesz.vs`/`vaesem.vs`/`vaesef.vs`（ratified 编码，K3 已验证）。轮密钥列主序 16 字节与参考 load_state 字节序一致；单块内核泛化 AES-128/192/256 轮数（10/12/14），替换 aes128/192/256_encrypt_block。与 Scloud+/Pavelor zvkned AES 同源。
- 此前误判域乘 base 为热点（clmul 化 1.0×）；深挖发现 **AES PRG 才是 160/256 计时主导**（pcprof 的 libc 主导含非计时 I/O 开销，误导模块级判断）。
- 160/256 四参数 6.86–24.62× target；384（Rijndael-256 256 位分组，zvkned 128 位不适用）/512（SHACAL2）非 AES，1.0× below_target（未优化）。

汇编入口：[asm/aes.S](../../../../vendor/ngcc-opt-rva23/sign-21/asm/aes.S)。

配置声明的 ISA 要求：`v`、`zvkned`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| ReSolveD-alpha-160f | [enc_ReSolveD-alpha-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-160f_rvv.c) |
| ReSolveD-alpha-160s | [enc_ReSolveD-alpha-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-160s_rvv.c) |
| ReSolveD-alpha-256f | [enc_ReSolveD-alpha-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-256f_rvv.c) |
| ReSolveD-alpha-256s | [enc_ReSolveD-alpha-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-256s_rvv.c) |
| ReSolveD-alpha-384f<br>ReSolveD-alpha-384s<br>ReSolveD-alpha-512f<br>ReSolveD-alpha-512s | enc 替换（AES 函数），但 PRG 走 Rijndael-256/SHACAL2，1.0× below_target |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| ReSolveD-alpha-160f | 6.85× | 15 |
| ReSolveD-alpha-160s | 16.95× | 15 |
| ReSolveD-alpha-256f | 12.47× | 15 |
| ReSolveD-alpha-256s | 24.57× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
