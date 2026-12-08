# _shared/keccak — Keccak-f1600 4 路并行 RVV 内核（实测结论：K3 上不建议采用）

[English](README-en.md)

- `gen_keccak.py` → `perm4.S`：`pqf_keccak4_permute(uint64_t s[25][4])`，lane-major 布局，
  e64 m1（VLEN≥256，vl=4），4 个独立状态并行。
- 设计：ρ+π 寄存器重命名（24 条原地 `vror.vi`，零移动）；θ 列奇偶 stage-major 交错；
  χ 3 临时 15 op/行调度、双行波交错；ι 查表 `vxor.vx`。左旋 n 以 `vror.vi (64-n)` 发射
  （binutils 2.46 无 `vrol.vi` 6-bit 立即数形式）。
- 正确性：Python 指令级模拟 ↔ 参考 XKCP ↔ hashlib SHA3-256 三方一致；
  K3 硬件 1000 次随机 4 状态差分逐位一致（2026-12-06）。

## 实测性能（K3 cpu2 @2.2GHz）

| 实现 | ns/置换 | 相对标量 |
|---|---:|---:|
| 参考 XKCP 标量（gcc -O2 全 march） | 523 | 1.00× |
| perm4 顺序调度 | 652 | 0.80× |
| perm4 交错调度 | 582 | 0.90× |

**根因**：K3 向量单元吞吐 1 op/cycle（e64/e32 m1 实测），依赖链延迟 2 cycle；
标量核跑 XKCP 达 ~3.75 IPC。4 路并行每状态每轮 ~39–44 条向量指令，
指令数下界即 ~1.2× 上限，无法抵消标量核宽度优势。

**结论**：保留内核与验证记录作为平台资产；SHAKE 家族及 Phoenix 等后续候选
**不做状态并行 Keccak**，转向字存储 squeeze、RVV 矩阵、向量化 unpack 等路径
（Keccak 置换占 SHAKE-128 耗时 44.6%，Amdahl 上限 ~1.8×）。
