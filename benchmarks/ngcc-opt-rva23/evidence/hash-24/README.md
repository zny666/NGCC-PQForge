# QuantaSylva（hash-24）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（3/3 参数达标：QSH-512 = 2.67×、QSH-768 = 2.66×、QSH-1024 = 2.62× pass，完整 KAT 通过）。w=32 路径改用 e32 + zvbb `vror.vi` 后 QSH-512 由 2.12× 提升至 2.67×。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-24/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：147 成员、5.3MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/qsh-1/`，板卡 k3-p213 `~/pqf-rva23-archive/qsh-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| QSH-512 | pass | 2.67× | pass |
| QSH-768 | pass | 2.66× | pass |
| QSH-1024 | pass | 2.62× | pass |

## 组件与结论

- **G_along（ChaCha 风格 ARX 四分之一轮）**：16 个四元组并行。axis0 连续 16 字块（a=s[0..15]…），axis1 stride-4 字。w=64 用 e64 m4 + `vror.vi`；**w=32 改用 e32 m2 + `vror.vi`**（原 e64 加载 + vsll/vsrl/vor 三指令移位旋转 + 0xffffffff 掩码）：e32 原生 32 位旋转单指令、加法自然模 2^32 无需掩码，跨步加载/存储用 vlse32/vsse32。旋转由 3 指令降为 1 指令，QSH-512 由 2.12× 升至 2.67×。
- **apply_plane（字置换）**：`vrgather.vv`。e64 m8 在 VLEN=256 下 VLMAX=32，置换保持低/高 32 字半区，故分两个 32 字块 gather（高半区索引减 32）。
- E3/R3/F3 与 sponge/padding 逐字保留参考。
- 差分：3 参数 × 150 次（含非字节对齐位长）450 次逐位一致。
- **QSH-512 提升**：原 w=32 移位旋转（vsll/vsrl/vor 三指令）改为 e32 `vror.vi` 单指令后达 2.67× pass。
