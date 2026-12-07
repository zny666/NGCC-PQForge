# MasterCube（hash-17）RVA23 优化证据（最终确认）

- **决定**：PROMOTE（3/3 参数 pass：MasterCube-512 2.45×、768 2.50×、1024 2.54×，完整 KAT 通过，90 样本）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/hash-17/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu6 绑核，Bianbu gcc 15.2.0。RVA23U64 子集（含 zvbb）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（sha256 核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 6`，完整 KAT。
- **归档**：148 成员、5.4MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/mcube-1/`，板卡 `~/pqf-rva23-archive/mcube-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| MasterCube-512 | pass | 2.45× | pass |
| MasterCube-768 | pass | 2.50× | pass |
| MasterCube-1024 | pass | 2.54× | pass |

## 组件与结论（逐个墙钟剖面核实中发现）

- MasterCube 为 SIMON 型分组置换哈希，状态 mc_state = 96 个 uint16（左右半各 xy_slice[6][8] = 48 lane）。
- **墙钟剖面（pcprof，193 个模块内采样）**：`MasterCube1024_plain`（内联 _core）占 **76.7%**、`_core_inverse` 17.1%、`ShiftRows` 5.2%。核心热点 MAndRXs：`state_r[i][j] = (ror16(x,alpha) & ror16(x,beta)) ^ ror16(x,gamma) ^ y`。
- **关键区分**：MAndRXs 是 **48 个独立 uint16 lane 的逐元素运算**（无串行依赖链），不同于比特切片 SWAR（uint64 位平面已 64 路并行）或串行 ARX。故 RVV e16 宽向量化有收益。
- **RVV 落地**（`asm/mcube.S` `pqf_mc_mandrxs`）：e16 m4（vl=48）+ zvbb `vror.vx` 三次 16 位旋转 + `vand`/`vxor` 组合，单内核覆盖全部 48 lane，替代 6×8 标量循环（每 lane 3 次 ror16 各需移位+或+掩码）。
- 此前结构普查把 MasterCube 归为"SIMON 型标量 SWAR POOR"，逐个剖面核实纠正：其 uint16 lane 逐元素结构实为 RVV 友好，落地后 3/3 pass。
- 完整 KAT 通过（3 参数）。
