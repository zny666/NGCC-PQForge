# 常数时间审查：HARE

[English](constant_time-en.md)

HQC 私有种子/秘密向量、恢复的消息、回退值 `sigma` 及共享秘密属于秘密。密文、公钥、盐及循环维度属于公开信息。此处跟踪参考构建使用的共享 `hare_core/ref` 解码器；不认证 x86/SVE 后端及生成的机器码。

`common/kem.c:166-251` 使用私有种子解密，重新加密，比较密文，并通过字节掩码选择回退值。Reed–Solomon 解码器显式采用固定的公开循环界限及掩码化 Berlekamp–Massey/擦除选择（`ref/reed_solomon.c:205-267`）；`ref/reed_solomon.c:33-37` 的 `gf_pow_alpha` 包含循环及表索引，但第 115、136、159、351 行的调用参数是公开循环位置，而非解码后的秘密符号。`ref/gf.c:156-195` 使用固定乘法/求逆链。KEM API 在 `common/kem.c:251` 返回解封装有效性状态；仅凭这一点不能推断存在额外的秘密系数泄漏。

解码器之外，`hqc_pke_decrypt`（`ref/hqc.c:185`）在每次解封装时通过 `hqc_dk_pke_from_string`（`ref/parsing.c:53-56`）及 `vect_generate_random_support1`（`ref/vector.c:62-93`）从私有种子重新展开 `y`；其拒绝循环、重复值重试及 XOF 补充均依赖该种子。

状态：在此代表性解码器中未从源码确认秘密索引查表或分支；私有种子采样器的循环次数依赖种子；本次审查未形成报告。全程序编译器/CPU 常数时间分析仍待完成。
