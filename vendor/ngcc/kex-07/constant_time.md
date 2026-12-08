# NEV-AKE 常数时间审查

[English](<constant_time-en.md>)

范围：`NEV-AKE-C1` 代表性参考实现；未穷尽追踪其他 C/R 和压缩变体。长期 PKE 密钥、拒绝秘密、临时 KEM 消息和派生会话密钥为秘密。身份、公钥、密文及固定长度为公开值。

- `NEV-AKE-C1/ake.c:96-106,169-174,205-211` 解密、重加密并选择正常/拒绝会话密钥。`NEV-AKE-C1/verify.c:15-24,39-46` 使用固定长度异或累积和掩码条件移动；秘密派生的有效性比特在已检查 AKE 路径中不控制提前返回。
- `NEV-AKE-C1/ake.c:21-93` 对固定大小转录和秘密组件哈希；引用的循环及输入大小由参数固定。公开消息验证和固定变体选择未作为秘密泄漏。

`ake_pke_decrypt_verify` 内的重加密包含依赖秘密的分支：`NEV-AKE-C1/owpke.c:136` 用解密消息哈希得到的 `rho` 调用 `poly_sample_r`（`ake.c:103-105`）；在 `ETA_R == 9` 下（C1 用 `-DPARAMS=7` 构建），它为 `poly_bias3_ternary`（`sample.c:198-219`），其中 `ternary3`（`sample.c:87-106`）以 `if (x < 243)` 拒绝流字节，并以依赖数据的次数补充流。GCC 15.2.0 在提交的 `-O3 -march=native -fomit-frame-pointer -std=c99` 下将检查保留为 `cmpb`/`ja`（`kex-07-3`）。它在 `verify`/`cmov` 选择之前运行；未进行计时测量。该路径未确认索引查表或可变除数位置。其他大量 NEV-AKE 变体和底层 NTRU 运算仍需审查；本说明不是整个候选的常数时间证明。
