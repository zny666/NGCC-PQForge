# QuantaSylva（hash-24）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（3/3 参数 target：QSH-512 = 5.92×、QSH-768 = 6.38×、QSH-1024 = 6.23×，完整 KAT 通过）。三步优化：w=32 路径改 e32 + zvbb `vror.vi`（2.12→2.67×）；apply_plane 由 vrgather m8 改字面下标全展开（2.67→4.1×）；再改**不相交循环原位搬移**（4.1→6×）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-24/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：147 成员、5.3MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/qsh-1/`，板卡 k3-p213 `~/pqf-rva23-archive/qsh-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| QSH-512 | pass | 5.92× | target |
| QSH-768 | pass | 6.38× | target |
| QSH-1024 | pass | 6.23× | target |

## 组件与结论

- **G_along（ChaCha 风格 ARX 四分之一轮）**：16 个四元组并行。axis0 连续 16 字块（a=s[0..15]…），axis1 stride-4 字。w=64 用 e64 m4 + `vror.vi`；**w=32 改用 e32 m2 + `vror.vi`**（原 e64 加载 + vsll/vsrl/vor 三指令移位旋转 + 0xffffffff 掩码）：e32 原生 32 位旋转单指令、加法自然模 2^32 无需掩码，跨步加载/存储用 vlse32/vsse32。旋转由 3 指令降为 1 指令，QSH-512 由 2.12× 升至 2.67×。
- **apply_plane（字置换）**：原 `vrgather.vv` e64 m8（VLMAX=32，两次 gather）→ 字面下标全展开（栈缓冲，256 ld/sd）→ **不相交循环原位搬移**。每个变体分解为 16 不动点 + 8 对换 + 8 个 4-循环，仅 ~96 条 ld/sd（循环内寄存器暂存，无需栈缓冲），较全展开再省 ~2.7× 访存。置换占 ~48% 耗时，QSH 由 4.1× 升至 ~6×。
- E3/R3/F3 与 sponge/padding 逐字保留参考。
- 差分：3 参数 × 150 次（含非字节对齐位长）450 次逐位一致。
- **收益叠加**：w=32 e32 `vror.vi`（旋转 3→1 指令）+ apply_plane 循环原位搬移（避大 vl vrgather 与栈往返），QSH-512 由 2.12× 累计升至 5.92× target。
