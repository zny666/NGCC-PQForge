# RVA23 优化性能

对应 [vendor/ngcc-opt-rva23](../../vendor/ngcc-opt-rva23/) 的目标目录。选定用户态配置为 RVA23U64；实测平台为 SpacemiT K3（RVA23U64 子集，VLEN=256）。

kem-35 Scloud+ AES/SM3 家族 10 参数（`RVA23_Assembly`）已有实测结果，完整 KAT 通过；[完整性能表](COMPARISON.md) · [完整 CSV](comparison.csv)。SHAKE 家族与其余候选待实现。

测量使用 SpacemiT K3，VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0 原生构建，`CLOCK_MONOTONIC_RAW` 分辨率 1 ns。每参数 30 样本 × 3 批次，AB/BA 交替、单进程，逐样本核对正确性和确定性公开输出。完整流程相对同平台参考实现的加速如下：

| 参数 | 完整流程加速 |
|---|---:|
| Scloudplus-128-AES-packed10 | 4.302× |
| Scloudplus-192-AES-packed10 | 3.901× |
| Scloudplus-256-AES-packed10 | 3.819× |
| Scloudplus-384-AES-packed10 | 3.616× |
| Scloudplus-512-AES-packed10 | 3.582× |
| Scloudplus-128-SM3-packed10 | 3.095× |
| Scloudplus-192-SM3-packed10 | 2.577× |
| Scloudplus-256-SM3-packed10 | 2.778× |
| Scloudplus-384-SM3-packed10 | 2.480× |
| Scloudplus-512-SM3-packed10 | 2.578× |

发布前需在测量证据中明确 RVA23U64 配置，以及实际 CPU、系统、工具链、可选密码扩展和向量长度条件。通用 `riscv64` 平台名称不足以生成 RVA23 结果。实测平台为 RVA23U64 子集时（当前参考基线实测于 SpacemiT K3，VLEN=256，缺 Zacas/Zabha/Zicclsm），证据须记录 `isa_profile: RVA23U64-subset`、完整 `isa_actual` ISA 字符串与 `isa_deviations` 差异清单；优化内核不得依赖缺失扩展。

本目录保存当前采用实现的 `COMPARISON.md` 和 `comparison.csv`。参考 API 结果放入 `../ngcc/rva23/`。完整原始样本、构建记录、源码与二进制快照及 KAT 生成向量保存在工作区外缓存；仓库保留采用源码、最终统计和必要说明。

候选名称与编号见 [完整索引](../../vendor/CANDIDATES.md)，现有结果见 [性能入口](../README.md)。

采用实现的精简证据按 `evidence/<候选 ID>/` 保存，每算法目录最多 100 KB（100,000 字节，所有参数与子目录合计）。发布检查命令为 `python3 tools/check_evidence_size.py`。
