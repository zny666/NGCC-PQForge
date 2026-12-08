# hash-35 Wish — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。Wish 是 AES 基哈希：状态 = num_lanes × 16 字节，
每步对全部 lane 做两轮 AESR（SubBytes+ShiftRows+MixColumns）+ rcon/tweak XOR + 字节混合层。

## 内核（asm/wish.S）

| 内核 | 内容 |
|---|---|
| `pqf_wish_aesr(state, num_lanes)` | AESR == zvkned `vaesem.vs`（零轮密钥）。lane[col*4+row] 即 AES 列主序，每 128-bit 元素组 = 一个 AES 状态。e32 m8 一条指令并行处理全部 lane（8/16）。 |
| `pqf_wish_mix(state, mix8, nbytes)` | 字节置换 temp[b]=state[mix[b]] → `vrgather.vv`（e8，uint8 索引，vd≠vs2）。 |

胶水 `wish_rvv.c`：参考 wish.c 逐字保留，仅将两处逐 lane AESR 循环替换为 bulk `pqf_wish_aesr`，
混合层字节循环替换为 `pqf_wish_mix`（uint8 索引表由参考 int 表生成）。

## 验证与测量

- 差分：2 配置 × 300 次随机消息（含非字节对齐位长）600 次逐位一致。
- 确认：Wish512 87.3×、Wish1024 164.9×（target，完整 KAT，30×3 配对）。
- 见 [证据](../../../benchmarks/ngcc-opt-rva23/evidence/hash-35)。
