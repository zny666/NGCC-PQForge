# Scloud+（kem-35）AES/SM3 家族 RVA23 优化证据

- **决定**：PROMOTE（9/10 参数达标确认；Scloudplus-384-SM3-packed10 为 2.480×，低于 2.5× 及格线，如实记录 below_target，不纳入达标声明）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-35/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz（userspace），kernel 6.18.3，Bianbu gcc 15.2.0 原生构建，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm；内核不依赖）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 批次交替，每参数完整 KAT（ngcc_kat 冻结清单）+ 逐样本正确性 + 确定性公开输出校验值比对。运行期间板上无其他计算负载。
- **归档**：完整证据包 `evidence.tar.gz`（273 成员，8.85MB，sha256 `2023816b81cbd094b0a9473a1d7edd3571061039d5e4496bef3786c2035bc66c`）含源码快照、构建收据、基线/优化模块二进制、全部原始样本与 KAT 生成向量、runner/harness 可执行文件。**按每算法证据目录 ≤100KB 的约定，完整包与成员清单存放于工作区外缓存**：宿主机 `~/pqforge-evidence-cache/rva23/scloud-plus-aes-sm3/`（evidence.tar.gz + manifest.json），板卡 k3-p212 `~/pqf-rva23-archive/scloud-plus-aes-sm3-1/`。本目录仅保留摘要、配对统计与收据哈希。
- **明细**：`results.json`/`comparison.csv` 为确认运行逐操作配对统计（基线/优化中位数、墙钟与进程 CPU 加速比）。

## 结果（端到端墙钟加速比，30×3 样本）

| 参数 | KAT | e2e | 状态 |
|---|---|---|---|
| Scloudplus-128-AES-packed10 | pass | 4.302× | target |
| Scloudplus-192-AES-packed10 | pass | 3.901× | target |
| Scloudplus-256-AES-packed10 | pass | 3.819× | target |
| Scloudplus-384-AES-packed10 | pass | 3.616× | target |
| Scloudplus-512-AES-packed10 | pass | 3.582× | target |
| Scloudplus-128-SM3-packed10 | pass | 3.095× | pass |
| Scloudplus-192-SM3-packed10 | pass | 2.577× | pass |
| Scloudplus-256-SM3-packed10 | pass | 2.778× | pass |
| Scloudplus-384-SM3-packed10 | pass | 2.480× | below_target |
| Scloudplus-512-SM3-packed10 | pass | 2.578× | pass |

## 未达标项分析（384-SM3）

n=m=1664、mbar=nbar=16：`sa` 内核（广播乘加）为 load/store 密集（每 16 MAC 4 条向量访存），mbar=16 时访存量翻倍。已识别改进：双 A 行批处理摊薄 C 行 load/store（每 32 MAC 6 条访存，−25%），需胶水按 2 行批量生成。strided unpack10 方案已微基准否决（K3 strided 访存无收益，1.458µs vs 标量 1.375µs）。

## 范围外

SHAKE 家族 5 参数未优化（参考 Keccak 已较快，基线 ~3.9ms；达 2.5× 需连同采样/打包优化，列为后续工作）。K3 密码指令 quirk（zvkned/zvksh/zvknha 用户态 SIGILL、zvbb 可用）与 march 教训见 `vendor/ngcc-opt-rva23/kem-35/README.md`。