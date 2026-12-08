# _shared/aes — AES-128 CTR 内核（Scloud+ 及后续候选共用）

[English](README-en.md)

| 文件 | 路径 | 适用 |
|---|---|---|
| `hw_ctr.S` | `pqf_aes128_ctr_zero(counter_start, block_count, schedule, out)`：zvkned `vaesz.vs/vaesem.vs/vaesef.vs`，8 块/迭代（e32 m4），VLEN 无关 | 有可用 zvkned 的主机（K3 已验证批准编码可执行） |
| `aes_word.c` | Te0-3 字表 AES-128 CTR（2 块交织 ILP），完整替换 `aes_reference.c`（sbox/密钥扩展/清零逐字保留参考语义） | **无 zvkned 主机的保底回退**（RVA23 不强制向量密码扩展） |

## 选择方式（构建期）

- 硬件路径：overlay 的 `/aes_reference.c → aes_hw.c`（胶水调用 `pqf_aes128_ctr_zero`），
  assembly 列表含候选本地 `asm/aes_hw.S`（`#include "../../_shared/aes/hw_ctr.S"`），
  `required_features` 含 `zvkned`。
- 回退路径：`/aes_reference.c →` 本目录 `aes_word.c`（经 `safe_input` 相对路径引用），
  去掉 `asm/aes_hw.S` 与 `zvkned`。两条路径接口与输出逐位一致。

## 验证记录（K3，2026-12-06）

- 硬件：FIPS-197 单块探针一致；300 次随机 CTR 差分（含奇数/大块数 ≤200）全部一致；
  Scloud+ AES×5 完整 KAT + 30×3 配对确认 **8.255–13.117×** 端到端（target）。
- 字表：2000 随机列 MixColumns 差分一致；Scloud+ AES×5 完整 KAT + 确认运行
  **3.571–4.305×**（target，归档 `scloud-plus-final`）。
- 历史误诊更正：早期"zvkned SIGILL"实为 `vrgather.vv vd==vs2` 重叠（规范禁止），
  与 AES 指令无关；批准编码 `vaesz/vaesem/vaesef` 在 K3 用户态可用。
