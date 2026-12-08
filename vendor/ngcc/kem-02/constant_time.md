# 常数时间审查：Amoeba

[English](constant_time-en.md)

秘密输入包括密钥生成随机币、`sk` 中的 PKE 密钥、封装消息 `m` 及随机币、恢复出的明文 `m`、回退种子和共享秘密。公钥和密文是公开的。本分析追踪 Amoeba-576 参考源码；各参考与优化参数集重复使用相同的汉明解码器和 KEM 包装器。这是源码层面的发现，未进行实测计时或密钥恢复实验。

`src/backend/ccakem.c:60-80` 使用 `sk` 解密，在解码器失败时提前返回，并按重新加密比较结果分支。在 PKE 解码器内，`src/backend/cpapke.c:438-447` 将由秘密派生的明文比特传给 `decode_ECC`；`src/backend/hamming.c:131` 按每个解码码字比特分支，`hamming.c:157-183` 按综合征分支，并在第 173 行索引 `syndrome_map[s_h_key]`。综合征由 PKE 私钥解密结果派生。因此，在 KEM 的有效性分支之前，查找地址和控制流就已经依赖秘密。`encode_ECC`（`hamming.c:111`）同样按每个消息比特分支，包括封装时的 `m`（`ccakem.c:46` → `cpapke.c:423`）以及重新加密时恢复出的 `m`（`ccakem.c:74`）。本发现不涉及公开长度与参数判断。

已有 `kem-02-1` 报告展示了错误密文比较导致的另一项完整密钥恢复缺陷；本常数时间调用轨迹并未声称发现第二种完整提取。带有明确范围限制的侧信道发现见 `report.md`。

除法跟进：私钥解密后，`src/backend/ccakem.c:74` 重新加密恢复出的 `m`；`cpapke.c:303-319` 在这一秘密派生路径上调用 `mod_down`。GCC `-O3 -march=native` 在 `mod_down` 中生成 `idiv` 指令（此处 Amoeba-576 独立构建中有五条）。除数 `q` 虽公开，但属于函数参数。这并非针对仅处理公开数据的压缩路径的攻击。`ccakem.c:61-62` 还暴露了显式解码器失败。此处尚未证明额外计时判据或该失败比特能在 `kem-02-1` 之外产生第二种密钥恢复攻击。

从仓库根目录复查：设置 `ref=kem-02/Implementations/Reference_Implementation/Amoeba-576/src`，然后运行 `cc -O3 -march=native -fPIC -std=gnu11 -w -fwrapv -DSECURITY_LEVEL=128 -I"$ref/symmetric" -I"$ref/backend" -I"$ref/api" -Iapi -S "$ref/backend/cpapke.c" -o - | rg -c '\bidiv'`；此独立构建输出 `5`。审查中计数为 11 的结果使用了不同编译上下文；与安全性相关的观察是存在硬件除法，而非具体条数。

尺寸优化构建线索：GCC `-Os` 还在解密路径的 `decode_MSB`（`cpapke.c:178-181`）中，以及处理私钥乘积的 `PolyMul`/`PolyMod`（`poly.c:60,89-95`）中生成除法。这些需要分别开展可观测通道及攻击分析。
