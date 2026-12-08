# AFS-KEX 常数时间审查

[English](<constant_time-en.md>)

范围：C128/C256/C512 参考实现，其中详细追踪了 C128 解封装路径。秘密包括持久 KEM 秘密多项式、恢复的封装消息、临时秘密和最终共享密钥。公开值包括公钥、密文、协议消息和固定实例长度。密文相关条件若在秘密密钥解密*之后*计算，并不一定是公开条件。

- 已确认的 C128 泄漏（`kex-02-2`）：`AFS_KEX_C128/kem.c:155` 调用 `indcpa_dec`；`indcpa.c:354-364` 计算 `mp = v - skpv*b` 并传入 `poly_tomsg`；`poly.c:174-193` 在舍入前按每个中心化系数的符号分支。系数同时依赖攻击者提供的密文和秘密多项式。GCC 在提交的 `-O2` 构建配置下为该分支生成条件跳转。除法分母是公开常量 `KYBER_Q`，因此支持该发现的是*分支*，而非可变除数延迟的主张。
- 对照：`AFS_KEX_C128/kem.c:164-170` 先完整比较，再以掩码条件移动选择最终共享密钥。`AFS_KEX_C128/indcpa.c:173-187` 从公开种子生成矩阵时拒绝部分 XOF 字；该循环不泄漏私钥。C256 和 C512 使用不同的无分支消息转换代码（`AFS_KEX_C256/poly.c:199-215`、`AFS_KEX_C512/poly.c:229-245`），因此此发现仅适用于 C128。

覆盖限制：本次对参考 KEM 和协议路径进行了源码及数据流审查，并检查了 C128 的 GCC 代码生成结果，未穷尽分析优化 AVX2 副本或每条机器指令。`Optimized_Implementation/AVX2/Implementations/Optimized_Implementation/` 下的 AVX2 副本在 `indcpa_dec` → `poly_tomsg` 路径上确有源码级分支：`resource-optimized/AFS_KEX_C{256,512}_AVX2/BWcoding.c:9-25`（`extract_masked_bits_u64`）检查每个解码比特，`{performance,resource}-optimized/AFS_KEX_C128_AVX2/BWcoding.c:75` 按硬判决的奇偶性分支；本树中未检查这些代码的编译输出。
