# Wish Hash（hash-35）RVA23 优化证据（最终确认）

[English](<RESULT-en.md>)

- **决定**：PROMOTE（2/2 参数 target：Wish512 = 87.3×、Wish1024 = 164.9×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-35/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验；板上无其他计算负载。
- **归档**：完整证据包 127 成员、3.6MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/wish-1/`，板卡 k3-p213 `~/pqf-rva23-archive/wish-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Wish512 | pass | 87.3× | target |
| Wish1024 | pass | 164.9× | target |

## 组件与结论

- **AES 轮层**：参考 `AESR = SubBytes+ShiftRows+MixColumns` 恰为 zvkned `vaesem.vs`（零轮密钥）。lane 布局 `lane[col*4+row]` 即 AES 列主序状态，每个 128-bit 元素组恰为一个 AES 状态。`pqf_wish_aesr` 用 e32 m8 一条 `vaesem.vs` 并行处理全部 lane（Wish512 8 lane / Wish1024 16 lane），取代参考逐 lane 的 16 次 S 盒查表 + ShiftRows + 64 次位串行 GF_Mul。
- **混合层**：参考逐字节 `memcpy(temp[b], state[mix[b]])` 改为 `vrgather.vv`（e8，uint8 索引表，vd≠vs2 遵守 K3 重叠规则）。
- 其余（padding/tweak/rcon/feedforward/squeeze）逐字保留参考语义。
- 差分验证：2 配置 × 300 次随机消息（含非字节对齐位长 0..32000）共 600 次逐位一致。
- 超越 AArch64 同候选（72×）：RVV 单指令处理全部 lane + 向量化混合层（ARM 混合层仍为标量）。
