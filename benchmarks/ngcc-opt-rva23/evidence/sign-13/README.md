# GreatWall（sign-13）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-13/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- GreatWall 签名 perf 剖面（GreatWall128f 参考）：**mix_columns_nb 39.38% + rijndael_encrypt_bytes 24.14% + shift_rows_nb 5.76% + rijndael_key_expand 2.61% ≈ 72% AES**，qs_gf137_mul_constraint 15.17%。
- **AES 硬件化**（`asm/aes.S` `pqf_aes_enc_block`，zvkned  ratified 编码，复用 sign-21 内核）：GreatWall 的 `aes_encrypt_block_portable` 为 128-bit 分组（nb=4）AES-128/192/256（按 SECURITY_PARAM 取 10/12/14 轮），CTR PRG（mq.c 等）主用此路径。改 `vaesz.vs`（ARK0）+ `vaesem.vs`（中间轮）+ `vaesef.vs`（末轮）单块硬件加密，round key 列主序 16 字节 stride=16。200 组随机密钥/输入差分匹配参考软 AES。
- aarch64 用 FEAT_AES+FEAT_PMULL+FEAT_SHA3；K3 以 zvkned 落地 AES 主热点。
- **未纳入的剩余点**：`aes_round_function_portable`（OWF 需 after_sbox 中间态，zvkned 单指令整轮不便提取）保持标量；Rijndael-192/256（192/256-bit 分组）zvkned 不适用；qs_gf137/gf521 为 QuickSilver **逐比特** GF 表示（bit 数组），clmul 化需字级重构，本轮未做。
- 完整 KAT 通过（GreatWall128f/192f/256f）。s 变体与 512 因单样本耗时过长未在本轮 qualify 纳入，源码已接入。

汇编入口：[asm/aes.S](../../../../vendor/ngcc-opt-rva23/sign-13/asm/aes.S)。配置声明的 ISA 要求：`v`、`zvkned`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| GreatWall128f<br>GreatWall128s<br>GreatWall192f<br>GreatWall192s<br>GreatWall256f<br>GreatWall256s | [aes_impl_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-13/aes_impl_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| GreatWall128f | 3.25× | 15 |
| GreatWall128s | 5.77× | 15 |
| GreatWall192f | 2.72× | 15 |
| GreatWall192s | 6.36× | 15 |
| GreatWall256f | 2.65× | 15 |
| GreatWall256s | 7.02× | 15 |
验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。

## 覆盖扩展与排除

本轮把配置早已声明、但从未发布的 `GreatWall128s/192s/256s` 纳入测量与发布（+3 模块）。三个 "s" 变体收益显著：**5.77× / 6.36× / 7.02×，全部 `target`**——"s" 版的签名路径更依赖 AES-CTR 扩展，正是 `aes_impl_rvv.c` 替换的部分。

**排除 `GreatWall512f` 与 `GreatWall512s`**：两者同样走 `aes_impl.c`，替换生效但实测仅 **1.01× / 1.00×**，即 512 级的瓶颈不在 AES。按既有纪律（如 DTRU-Prime 0.996× 排除），无收益的参数不计入采用覆盖，已从 `implementation.json` 与 CSV 移除。完整 KAT 8/8 通过（含被排除的两个）。
