# JuziHash（hash-13）RVA23 优化证据（最终确认）

- **决定**：PROMOTE（2/2 参数达标：JuziHash-512 = 3.57× target、JuziHash-1024 = 3.55× target，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-13/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu5 绑核（cpu2 被 Galas 确认运行占用），Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（sha256 逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 5`，AB/BA 交替，完整 KAT + 逐样本正确性校验。
- **归档**：128 成员、3.6MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/juzi-1/`，板卡 k3-p212 `~/pqf-rva23-archive/juzi-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| JuziHash-512 | pass | 3.57× | target |
| JuziHash-1024 | pass | 3.55× | target |

## 组件与结论

- Juzi 为 256 字节状态、24 轮 SPN 置换（每轮 add_rc → subbytes → MDS → byteperm）。
- **墙钟剖面（pcprof ITIMER_PROF，非运算计数）**：参考 `juzi_update_dm`（含内联 subbytes/byteperm/add_rc）占 **69.1%**、`juzi_ref_mds_group` 占 **29.2%**。
- **subbytes 向量化**（`asm/juzi.S` `pqf_juzi_subbytes`）：S-box 为 3 次依赖的 16 项 nibble 查表（r1=l0^S4[r0], r2=r0^S4[r1], r3=r1^S4[r2]）。用 e8 m4（128 字节/迭代，2 迭代覆盖 256 字节）+ 3 条 `vrgather.vv`（16 项表驻留 v8）并行处理全部字节，替代逐字节标量查表。
- **MDS 向量化**（`pqf_juzi_mds`）：GF(2^8) 循环矩阵 [2,3,1,1]，xtime=(x<<1)^((x>>7)?0x1b:0) 用 e8 m1（32 字节/块）`vsll/vsrl/vmsne+vxor.vx` 掩码归约，4 块并行 XOR 组合，2 组覆盖 256 字节。
- **byteperm 向量化**（`pqf_juzi_byteperm`）：3 种模式（round%3）的字节旋转预计算为 256 字节索引表（`.rodata`，已校验为合法置换），单条 `vrgather.vv`（e8 m8）完成整状态置换，替代带模运算的标量 rotate_left + memcpy。
- 仅 subbytes+MDS 时 2.45×/2.26×；加入 byteperm 后提升至 3.57×/3.55×（target）。
- 完整 KAT 通过（512/1024 两参数）。
