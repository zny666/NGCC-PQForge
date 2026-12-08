# ADKEX 常数时间审查

[English](<constant_time-en.md>)

范围：ADKEX-128 的代表性参考实现；256/512 具有相同的协议结构，但未审计机器码。响应方持久保存的 KEM `sk_B`、发起方临时解封装密钥、临时 KEM 消息、PRNG 随机币和最终共享秘密均为秘密。公钥、`m1/m2` 密文、其固定长度和转录标签为公开值。

- `ADKEX-128/KEX_AlgorithmInstance.c:53-54,71-72,96-97` 生成秘密的长期及临时随机币，然后调用确定性核心。`ADKEX-128/adkex_derand.c:68-99` 将秘密密钥传入解封装和 KDF。
- `ADKEX-128/dkecca.c:95-114` 解密并重新加密，然后使用 `DKE_verify` 和 `DKE_cmov` 实现隐式拒绝。二者在 `ADKEX-128/verify.c:16-37` 中均为固定长度、基于掩码的循环；在该路径中未发现依赖秘密的提前退出比较。
- `ADKEX-128/dke_utils.c:72-81`（`DKE_USE_OPT_C` 变体，由 `parameters.h:43-44` 始终定义，`build.sh` 通过 `-DDKE_FORCE_SCALAR` 选择）用 `-(int16_t)((byte >> j) & 1)` 转换私有随机比特，避免依赖秘密比特的分支和表索引；位于 `:85-93` 的 `DKE_cmov_int16` 变体未编译进本构建。`ADKEX-128/dke_hash.c:96,120,137` 中的哈希长度条件检查公开配置或长度。

在这些已追踪路径中，未确认新的依赖秘密的分支、查表或可变除数位置。这并非常数时间证明：AVX2/AArch64 实现和全部编译器输出均在本次审查范围之外。
