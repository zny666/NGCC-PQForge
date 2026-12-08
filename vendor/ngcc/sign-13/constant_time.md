# 常数时间审查：13 GreatWall

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations/Reference_Implementation/GreatWall256s/SIG_AlgorithmInstance.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：见证/私钥，以及各证明的随机带（公开前）。公开数据：验证密钥、消息、Fiat–Shamir 挑战和打开的转录。

- 分支/循环追踪：`Implementations/Reference_Implementation/GreatWall256s/SIG_AlgorithmInstance.c:54`；包装层检查签名返回码；实际的 Pylon/Faest 见证路径位于参考目录更深处，此检查不能为其提供认证。
- 秘密依赖的域运算：`faest_sign`（`GreatWall256s/faest.c:518`）每次经 `faest_unpack_secret_key` → `faest_compute_witness`（`faest.c:73,146`）从私钥重新计算见证，后者将密钥派生状态提升到固定指数次幂（`faest.c:261,277`）。参考乘法 `ref_gf_mul` 按一个操作数的各位分支（`block_impl.h:93`），`ref_reduce_poly` 按乘积的各个高位分支（`block_impl.h:74`）。`block_impl.h` 在八个参考目录中相同；优化版 `block_impl.h` 使用 `_mm_clmulepi64_si128`，且没有 `ref_gf_mul`。这是源码层面的观察，尚未测量。
- 查表 S 盒：参考 AES（`GreatWall256s/aes_impl.c:6`）在密钥扩展中以密钥字节索引 `aes_sbox`（`aes_impl.c:81–88`），在 `sub_bytes_nb` 中以状态字节索引（`aes_impl.c:39`）；AES-CTR PRG 用 GGM 种子作为密钥（`prgs.h:68`）。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
