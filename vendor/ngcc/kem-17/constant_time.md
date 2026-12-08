# 常数时间审查：HEP-QC

[English](constant_time-en.md)

长期秘密种子展开为私有向量 `y`、混合矩阵 `t` 及列置换 `p`；恢复的明文、回退值 `sigma` 及共享秘密属于秘密。公钥及密文属于公开信息。此处跟踪 `Implementations/Implementations/ref` 及其共享 `common` 源码；x86_64 PKE 文件调用同样的共享置换/求逆例程。

`ref/KEM_HEP_QC.c:165-212` 通过 `hep_qc_pke_decrypt` 解封装。`ref/PKE_HEP_QC.c:185-220` 从秘密种子恢复 `y,t,p`，计算 `v-u*y`，应用私有 `p`，解码，并对私有 `t` 求逆。`common/vector.c:498-503` 中，`P[old_col]` 是传给 `vect_set_bit` 的索引；`vector.c:477-485` 按对应位分支并写入 `out[col >> 6]`。因此内存地址暴露私有置换。此外，`vector.c:369-408` 每次解封装都按私有混合矩阵元素选主元并分支。这些是直接依赖秘密的内存/控制流操作，而非公开值分支。

未展示远程测量或完整私钥恢复；`report.md` 包含范围受限的实现发现。复现证据是直接的源码调用链跟踪，而非计时基准。

额外的重新展开跟踪：每次解封装调用 `common/parsing.c:23-31`，其中私有种子 XOF 驱动 `common/vector.c:64-76` 的拒绝循环、`:343-357` 的重试直至可逆的矩阵生成，以及 `:416-423` 的 Fisher–Yates 选择。后者计算 `x % bound`，即使 `bound` 公开，GCC `-O2` 也生成硬件除法。这些强化了范围受限的侧信道发现 `kem-17-5`，但不是另行展示的提取路径。独立地，`kem-17-1` 已无需计时便恢复完整密钥，因为密钥生成可公开复现。
