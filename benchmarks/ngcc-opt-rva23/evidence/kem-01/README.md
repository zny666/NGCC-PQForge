# Aigis-Enc+（kem-01）RVA23 优化证据

[English](<README-en.md>)

- **决定**：PROMOTE（3/3 参数达标确认，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-01/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm；内核不依赖）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验。运行期间板上无其他计算负载。
- **归档**：完整证据包 `evidence.tar.gz`（152 成员，595KB，sha256 `1159d92d9efcd1091e416dc78b359805ff99f882a33204c108811e6c4f98285c`）。按 ≤100KB/算法政策存放工作区外缓存：宿主机 `~/pqforge-evidence-cache/rva23/aigis-enc-plus/`，板卡 k3-p212 `~/pqf-rva23-archive/aigis-enc-1/`。

## 结果（端到端墙钟加速比，30×3 样本，确认运行）

| 参数 | KAT | e2e wall | e2e cpu | 状态 |
|---|---|---|---|---|
| Aigis-enc1 | pass | 2.820× | 2.796× | pass |
| Aigis-enc2 | pass | 2.518× | 2.507× | pass |
| Aigis-enc3 | pass | 2.529× | 2.524× | pass |

## 优化组件

1. **共享硬件 SM3**（`_shared/sm3/hw_compress.S`）：K3 草案编码 vsm3me/vsm3c（从板上 OpenSSL 提取验证），170ns/block vs 参考 947ns（5.6×）；替换 auxfunc 与 **DRNG 的独立 SM3 副本**（关键：DRNG 占随机数路径全部 SM3 流量）。pseudoXOF 重写为纯栈无 malloc 链式硬件压缩。
2. **RVV NTT/invNTT**（asm/ntt.S，gen_ntt.py 生成）：SEW=16，8 指令 Montgomery（vmul/vmulh+借位掩码），宽化 Barrett，vlseg2 对层；**小层（step 2/4/8）跨块跨步向量化 + 向量 zeta**（8 蝶形/序列）。200 轮随机 fwd+inv 差分逐位一致。
3. **RVV 点乘 Karatsuba**（asm/poly.S，gen_poly.py 生成）：poly_mont_mul SEW=16（浅层输入安全）；mont_mul4 SEW=32（深层 Karatsuba 输入达 8q，复刻参考 int32 回绕与 **barrett 前 int16 截断**语义）。300 轮差分含 8q 范围全一致。

## 关键教训

通用 K3 平台约束见[优化说明](../../../../docs/zh/optimization.md#rva23-与-k3)。

- DRNG 自带 SM3 副本必须一并替换（1.37×→2.45× 的差距来源）。
- K3 窄化指令：binutils vnsrl 编码错误、vnclip 源须偶数寄存器、窄化按 vtype SEW。
- 深层 Karatsuba 的 int16 截断点必须逐位复刻。
- 板间差异 ~1-3%：阈值附近参数（enc2/3）的最终确认统一在同一板（212）完成。
