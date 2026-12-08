# 常量时间审查 — kem-23 Mito

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations/Reference_Implementation/Mito-1-256/KEM_AlgorithmInstance.c`；九个实例的源码除 `parameters.h` 外逐字节一致，但 Mito-1-128 与其他八个相比，在 `KAT_KEM.c` 和 `KEM_AlgorithmInstance.c` 末尾多一个换行，在 `symmetric.h` 多一条 `#include "parameters.h"`；`Optimized_Implementation/` 与参考目录逐字节一致（`diff -rq`）；本次源码审查不为编译后的机器码提供认证。

含秘密的值：私有解封装密钥、恢复的消息/错误状态、拒绝秘密与共享秘密。公开值：公钥、密文与编码长度。解码器的结果不会仅因其密文输入公开就自动成为公开值。

- 源码追踪：`Implementations/Reference_Implementation/Mito-1-128/vector.c:52` — `mito_kem.c:127-134` 将持久 PKE 种子传入 `mito_pke_decrypt`；`mito_pke.c:128-134` 和 `parsing.c:15-19` 在每次解封装时重新展开它。因此采样器在 `vector.c:52-73` 的拒绝和重复检测分支具有依赖秘密的迭代次数。
- 分支、索引访问与除法/取余：除上述已追踪操作数外，同一采样器在 FO 重加密中以解密消息派生的种子运行三次（`mito_kem.c:138-142` → `mito_pke.c:93-95` → `vector.c:56,63`）；Reed–Muller 峰值搜索根据解密字变换的结果分支（`reed_muller.c:147,149`），按峰值位置索引（`:162-163`），并在 Mito-E 实例中根据擦除测试分支（`:242`）。公开种子的拒绝采样与固定除数算术不视为泄漏；尚未证明不存在其他泄漏。

评估：源码已确认依赖秘密种子的工作量，类似 TriQ/QUBE 问题。实测计时证据与密钥恢复分析仍待完成；不对解码器提供常量时间保证。

复现方式是在所引位置进行源码/数据流检查。远程计时结论需要保持公开输入相同、改变秘密状态的重复测试，以及独立的公开值对照。
