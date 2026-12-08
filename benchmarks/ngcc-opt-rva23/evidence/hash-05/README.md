# uHash（hash-05）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（3/3 参数 target：uHash-512 = 4.69×、uHash-768 = 4.79×、uHash-1024 = 4.94×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-05/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：147 成员、5.3MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/uhash-1/`，板卡 k3-p213 `~/pqf-rva23-archive/uhash-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| uHash-512 | pass | 4.69× | target |
| uHash-768 | pass | 4.79× | target |
| uHash-1024 | pass | 4.94× | target |

## 组件与结论

- uHash 为 nibble SPN 分组密码（32 字节状态 = X[16]‖Y[16]，52 轮）构成的海绵哈希。三参数共用同一 RoundFunction/KeySchedule，仅分支数 A 与 IV 不同。
- **整轮向量化**（`asm/gen_uhash.py → asm/uhash.S`，e8 m1，32 字节状态恰合 VLEN=256 单向量）：
  - S 盒为 nibble -wise（高低 nibble 各经同一 4 位置换 P4），用 16 项 vrgather 替代 256 项查表；
  - ROL32_4/8/20 化为 4 字节组内 vrgather（IDX8/IDX16/IDX3）+ nibble 移位；
  - NibblePermuitation 用 hi‖lo 展开 + 两条复合索引（IE/IO）vrgather 一次完成 32-nibble 置换与打包。
- **消除定长堆分配**：参考 BlockCipher 每次调用 malloc/free 54 个轮密钥块（uHash-1024 每哈希 8 次 = 432 对），顶层亦 malloc 18 个 32/128 字节缓冲。改为栈数组后，仅变长消息 M 保留 malloc；并利用 RoundFunction 先载 P 后存 C 的别名安全性改为原地迭代，省去每轮 32 字节回拷。此项将加速由 ~2.7× 提升至 ~4.7–4.9×（malloc 为 Amdahl 固定开销）。
- 差分：3 参数 × 300 次（含非字节对齐位长与随机消息）900 次逐位一致，并校验输出缓冲无越界。
