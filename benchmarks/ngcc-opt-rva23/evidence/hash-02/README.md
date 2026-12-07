# AXIS（hash-02）RVA23 优化证据（最终确认）

- **决定**：PROMOTE（3/3 参数 pass：AXIS-512 3.12×、768 2.62×、1024 2.91×，完整 KAT 通过，90 样本）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-02/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu6 绑核，Bianbu gcc 15.2.0。RVA23U64 子集。
- **基线重冻说明**：hash-02 原 published baseline 构建于 k3-p213（已清理丢失），212 重建 sha 与原值不符（仅嵌入绝对构建路径不同，源码/工具链 Bianbu 15.2.0 完全一致、功能等价）。经授权在 212 重新冻结 baseline（更新 performance.json 中 hash-02 三条 module_sha256 为 212 重建值），confirm 运行对 baseline/optimized 双方均在 212 新鲜测量。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 6`，完整 KAT + 逐样本 public_case_fnv1a64 校验一致。
- **归档**：sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/axis-1/`，板卡 `~/pqf-rva23-archive/axis-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| AXIS-512 | pass | 3.12× | pass |
| AXIS-768 | pass | 2.62× | pass |
| AXIS-1024 | pass | 2.91× | pass |

## 组件与结论（TRIKE 式公开常量预计算）

- AXIS 为比特串行布尔寄存器机哈希。墙钟剖面（pcprof，68 模块内采样）：`axis_reupfull_constant_seq32` 占 **61.8%**、`axis_soa_hash1024_byte_aligned` 26.5%。
- 热点 `axis_reupfull_constant_seq32` 是**逐位提取循环**：32 beat × 8 寄存器 = 256 次 `axis_get_bit`，从公开固定的 1536 位初始化常量流（k_axis_init_words[8][3]）按 stride 8 取位组装 message_seq。
- **关键洞察**：message_seq[j] = 常量流第 (position+k*8+j) mod 1536 位（k=0..31），仅是 position=(padded_bits+beat*8)%1536 的**纯函数**，常量公开固定 → 可离线预计算全部 1536 个 position 的结果。
- **RVV 落地**（`asm/axis.S` `pqf_axis_reupfull`）：离线生成 table[1536][8] uint32（已对照参考循环逐位验证 0 误差）嵌入 .rodata；运行时算 position + 32 字节查表拷贝，替代 256 次逐位 get_bit + 进位分支。
- 与 TRIKE 位平面解码器同属"公开输入/常量 → 预计算消除逐位 gather"的算法级重构，映射到 K3 收益显著（3/3 pass）。
- 完整 KAT 通过（3 参数），逐样本输出校验一致。
