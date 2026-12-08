# hash-04 CHAMP — RVA23（K3 实测）融合 mulmod + 加法链求逆优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。CHAMP 为 GL(2,F_p) Cayley 图游走哈希，p 为伪梅森素数（CHAMP-512: 2^128−15449，u128；CHAMP-1024: 2^256−36113，u256）。每字节乘预计算 2×2 矩阵，末尾 4 分量 Fermat 求逆。

## 内核（asm/gen_champ.py → asm/champ.S，纯标量 mul/mulhu）
- `pqf_champ_mulmod256(r,a,b)` / `pqf_champ_mulmod128(r,a,b)`：operand-scanning 竖式乘法 + 伪梅森折叠归约全部寄存器化，无中间内存往返；原生 mulhu 替代参考 32 位拆分 u64_mulhi。归约：hi·c 折叠 → 加 lo → 至多一次条件减 p（r≥p 等价 r+c 溢出）。
- 128 位路径仅用 caller-saved 寄存器（limb 按需载入），无栈帧。

## 胶水
`champ_rvv.c`（u256）/`champ512_rvv.c`（u128）：mulmod 调汇编；invmod 用加法链——p−2 高位连续 1（240/112 个），以 b16=a^(2^16−1) 倍增链构造 a^(2^n−1)，移位 16 位再乘 a^L（L=0x72ED/0xC3A5）。mulmod 次数 458→~300（1024）、248→~162（512）。`implementation.json` 用 overrides 按参数分派两套胶水（512 与 1024 字长/素数不同）。

## 验证
2 参数 × 500 次差分（含非字节对齐位长、随机消息、越界守卫）逐位一致；完整 KAT + 30×3 确认 CHAMP-1024 3.11×（pass）、CHAMP-512 2.41×（below_target，如实记录）。
## 复核更新（二叉 Euclid 求逆）
CHAMP 为公开输入哈希，求逆无秘密 → 以变时**二叉扩展欧几里得**（`shr1`/`half_mod`/`sub_mod`，~256/512 次移位减法）替代定时 Fermat 加法链。组件剖面（clock_gettime 微基准）证实求逆占参考 1024 的 82.5%、优化后 512 的 59.3%。结果：512 2.41×→3.03× pass，1024 3.11×→3.63× target。
