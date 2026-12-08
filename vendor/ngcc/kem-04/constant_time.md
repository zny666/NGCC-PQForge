# 常数时间审查：BAG-Piglet

[English](constant_time-en.md)

`sk` 中的主种子展开为 PKE 私钥；PKE 明文、回退值和共享秘密均属于秘密数据。密文、公钥和盐值是公开数据。本次审查追踪 bag_piglet128 参考实现；其他提交的参数目录也具有相同的源码结构。这是源码级审计，并非经过测量的远程攻击。

`src/common/ccakem.c:125-132` 展开 `sk` 并解密公开密文。`src/scheme/bag_piglet.c:325` 实现该私钥解密；解码字进入 `src/common/augabidulin.c:70-133`，后者调用 `gabidulin_code_decode_3`。在 `src/common/gabidulin.c:273-294` 中，依赖数据的搜索检查域上的差异值并改变主元索引 `j`；`gabidulin.c:299-390` 根据差异值分支，执行不同的多项式更新。因此，解码器具有依赖秘密的分支和内存访问。`src/common/ccakem.c:136-142` 中无分支的最终秘密选择无法消除此前的泄漏。密钥生成中的 `seed == NULL` 分支以及公开编码和长度判断不是漏洞。不过，`ccakem.c:130` 在每次解封装时都从秘密种子重新运行 PKE 密钥生成，其支撑采样器根据展开秘密种子的比特及位置分支（`src/ffi/ffi_vec.c:61,121,147`）；`src/rbc/rbc_elt.c:135-160` 中的域约简循环会反复执行，直到高位部分为零。

尚未通过这些侧信道展示完整密钥恢复或共享秘密提取。源码级见证是上述调用链和依赖数据的主元循环；限定范围的发现见 `report.md`。
