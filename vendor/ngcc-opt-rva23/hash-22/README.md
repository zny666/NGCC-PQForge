# hash-22 Pavelor — RVA23（K3 实测）硬件 AES 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。Pavelor 哈希核心 paff 置换：20 块状态 × 24 轮，每轮 19 次 AES 单轮（`aesenc`）+ 块 7 注入轮常数。

## 内核（asm/pavelor.S）
`pqf_pavelor_aesenc(msg, key, out)`：`vsetivli 4,e32,mf2` 载入 msg/key 各 16 字节，`vaesem.vs`（zvkned）单指令完成 SubBytes→ShiftRows→MixColumns→AddRoundKey 中间轮，存回 out。胶水 `pavelor_rvv.c` 保留参考 paff 结构，仅将逐字节 S 盒 + GF 乘的 `aesenc` 体替换为该汇编调用。

## 回退
无 zvkned 硬件时可用 `_shared/aes/aes_word.c` 字表 AES（保底，见 `_shared/fallbacks.json`）。

## K3 注意
zvkned  ratified 编码（vaesz/vaesem/vaesef）在 K3 实测可用；e32 mf2 处理单 16 字节块。

## 验证
3 参数差分逐位一致；完整 KAT + 30×3 确认 9.52×/9.45×/11.85×（target）。
