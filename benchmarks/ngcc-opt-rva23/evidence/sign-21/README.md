# ReSolveD-ɑ（sign-21）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-21/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- ReSolveD 的 PRG（prg.c）按 csp 选模式：160/256 用 **AES-CTR**（参考 enc.c 软 AES：aes_sbox[256] 查表 + sub_bytes/shift_row/mix_column 逐轮）；384 用 Rijndael-256（256 位分组）、512 用 SHACAL2（SHA-256 基）。
- **zvkned 硬件 AES**（`asm/aes.S` `pqf_aes_enc_block`）：参考 aes_encrypt 标准结构（ARK0 + 中间轮 SB/SR/MC/ARK + 末轮 SB/SR/ARK）对应 zvkned `vaesz.vs`/`vaesem.vs`/`vaesef.vs`（ratified 编码，K3 已验证）。轮密钥列主序 16 字节与参考 load_state 字节序一致；单块内核泛化 AES-128/192/256 轮数（10/12/14），替换 aes128/192/256_encrypt_block。与 Scloud+/Pavelor zvkned AES 同源。
- 此前误判域乘 base 为热点（clmul 化 1.0×）；深挖发现 **AES PRG 才是 160/256 计时主导**（pcprof 的 libc 主导含非计时 I/O 开销，误导模块级判断）。
- **384 级的真正热点是 GF(2^8) 域乘,不是 AES 结构**。`enc.c` 按 csp 分派:160→`aes192_encrypt_block`、256→`aes256_encrypt_block`(两者已硬件化),**384→`rijndael256_encrypt_block`**。后者是 256 位分组 Rijndael,zvkned 的 AES 指令固定作用于 128 位分组,套不上。但其 `mix_column` 只乘常数 0x02/0x03,而 `bf8_modulus = 0x1B`,故有精确恒等式 `bf8_mul(x,0x02) == xtime(x)`、`bf8_mul(x,0x03) == xtime(x)^x`。参考的 `bf8_mul` 是逐比特串行实现(8 轮 × 约 6 条指令 ≈ 48 条标量指令/次),perf 实测占 384f 运行时 **70%**。用 `PQF_XTIME` 特化 `mix_column` 后降到约 4 条指令。
- **此前漏接 SM3**:overlay 原先只替换 `enc.c`,`assembly` 里只有 `asm/aes.S`。perf 显示 512f 的 **软件 `sm3_bit_compress` 占 37.76%**。8 个实例的 `auxfunc.c`/`drng.c` 逐字节相同且契约匹配共享内核,故补 `asm/sm3.S` 与一对胶水覆盖全部参数。
- 另补 `generic_aes_ecb_encrypt` 的三处多块循环到硬件内核(此前只替换了单块封装);Rijndael-192/256 的两处调用保留软件,因为它们是 192/256 位分组。
- **结果**:160f 7.95×、160s 20.75×、256f 17.16×、256s 32.75×、**384f 3.57×、384s 4.00×**(六个 target);512f 1.47×、512s 1.41×(below_target,但相对此前的 0.99×/1.00× 是真实增量,故保留)。384 两参数从 1.00× 修复到达标。

汇编入口：[asm/aes.S](../../../../vendor/ngcc-opt-rva23/sign-21/asm/aes.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-21/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvkned`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| ReSolveD-alpha-160f | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-160f_rvv.c) |
| ReSolveD-alpha-160s | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-160s_rvv.c) |
| ReSolveD-alpha-256f | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-256f_rvv.c) |
| ReSolveD-alpha-256s | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-256s_rvv.c) |
| ReSolveD-alpha-384f | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-384f_rvv.c) |
| ReSolveD-alpha-384s | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-384s_rvv.c) |
| ReSolveD-alpha-512f | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-512f_rvv.c) |
| ReSolveD-alpha-512s | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-512s_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| ReSolveD-alpha-160f | 7.95× | 15 |
| ReSolveD-alpha-160s | 20.69× | 15 |
| ReSolveD-alpha-256f | 17.24× | 15 |
| ReSolveD-alpha-256s | 32.88× | 15 |
| ReSolveD-alpha-384f | 3.57× | 15 |
| ReSolveD-alpha-384s | 3.96× | 15 |
| ReSolveD-alpha-512f | 1.47× | 15 |
| ReSolveD-alpha-512s | 1.43× | 15 |
验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
