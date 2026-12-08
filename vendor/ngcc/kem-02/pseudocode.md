# kem-02 Amoeba：算法概述

[English](pseudocode-en.md)

基于 RLWE 的 KEM，定义于一般分圆环 `R_q = Z_q[X]/(X^{kn} - X^{kn/2} + 1)`（m = 2^s·3^t，n = φ(m) = m/3）。困难性：非对偶 Ring-LWE（规范定义 2.1）。IND-CPA PKE（§1.3）通过文献 [10] 的 `FO^{⊥}_{ID(pk),m}` 变换（§1.4）提升为 IND-CCA2 KEM。五组参数的消息 / 共享秘密长度均固定为 512 比特；级联的 MSB + 缩短扩展汉明码（§2.3.2）用于降低解密失败率。Nussbaumer 技巧将 `R_q ≅ A_q[X]/(X^k - Y)` 映射到所有参数集共用的 `A_q = Z_q[Y]/(Y^n - Y^{n/2}+1)`（“Amoeba”），从而一个 NTT 模块服务所有实例。

规范：`kem-02-spec.pdf`（32 页，英文），§1.3–§1.5，算法 1–7。

## 参数

规范表 3（§1.5）。所有参数集均采用 `m = 864 = 2^5·3^3`、`n = φ(m) = 288`、`q = 3457`。

| 参数 | Amoeba-576 | -864 | -1152 | -1728 | -2304 | 含义 |
|---|---|---|---|---|---|---|
| q | 3457 | 3457 | 3457 | 3457 | 3457 | 素数模数，m \| q-1 |
| n | 288 | 288 | 288 | 288 | 288 | 子环 A_q 的次数 |
| k | 2 | 3 | 4 | 6 | 8 | X^k = Y；RLWE 维度 = kn |
| kn | 576 | 864 | 1152 | 1728 | 2304 | 环维度 |
| ℓ | 523 | 523 | 523 | 523 | 523 | 码字长度（Trunc 的目标长度） |
| η1 | 2 | 1 | 1 | 1 | 1 | s、s' 的 CBD 参数 |
| η2 | 2 | 2 | 1 | 1 | 1 | e、e1、e2 的 CBD 参数 |
| (d0,d1,d2) | (10,10,5) | (10,11,6) | (11,10,6) | (11,11,6) | (12,12,7) | b、c1、c2 的 ModDown 位宽 |
| DFR | 2^-133.3 | 2^-208.6 | 2^-267.9 | 2^-229.3 | 2^-205.3 | 规范表 4 |
| 声称的安全性 | 128.4 | 198.3 | 266.5 | 423.8 | 585.3 | 比特，经典 Core-SVP（表 5） |
| （量子） | 112.5 | 173.8 | 233.5 | 371.4 | 512.9 | 比特，Core-SVP 0.2563β |

尺寸（字节）：规范表 4 / 公式 (4)–(6) 与构建出的参考库对照：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| Amoeba128 / -576 | 784 | 784 | 1712 | 1712 | 1047 | 1047 | 64 | 是 |
| Amoeba192 / -864 | 1144 | 1144 | 2504 | 2504 | 1581 | 1581 | 64 | 是 |
| Amoeba256 / -1152 | 1648 | 1648 | 3440 | 3440 | 1833 | 1833 | 64 | 是 |
| Amoeba384 / -1728 | 2440 | 2440 | 5096 | 5096 | 2769 | 2769 | 64 | 是 |
| Amoeba512 / -2304 | 3520 | 3520 | 7040 | 7040 | 3914 | 3914 | 64 | 是 |

尺寸无差异。实现列为 OBSERVED 的 `*_get_*_len_bytes()` 数值，精确复现公式 (4)–(6)。例如 -576 的 pk = 64 + ⌈10·2·288/8⌉ = 784，ct = ⌈10·2·288/8⌉ + ⌈5·523/8⌉ = 720+327 = 1047，sk = ⌈12·2·288/8⌉+784+64 = 1712。

## 伪代码

### PKE.KeyGen（算法 5）
```
 1: ρ, σ ← {0,1}^512
 2: â := Parse(XOF(ρ))
 3: s ← ψ_η1(PRF(σ, 0x00));  e ← ψ_η2(PRF(σ, 0x01))
 4: ŝ := NussNTT(s)
 5: b := InvNussNTT(ŝ ∘ â) + e
 6: t := Pack(ModDown(b, d0))
 7: return sk := ŝ,  pk := (ρ, t)
```
### PKE.Enc（算法 6）：m ∈ {0,1}^512，随机币 r ∈ {0,1}^512
```
 1: â := Parse(XOF(ρ));   b' := ModUp(Unpack(t), d0)
 2: s' ← ψ_η1(PRF(r,0x02)); e1 ← ψ_η2(PRF(r,0x04)); e2 ← ψ_η2(PRF(r,0x08))
 3: ŝ' := NussNTT(s');  b̂' := NussNTT(b')
 4: u := InvNussNTT(â ∘ ŝ') + e1
 5: v := InvNussNTT(b̂' ∘ ŝ') + e2 + Encode(m)
 6: c1 := Pack(ModDown(u, d1));  c2 := Pack(ModDown(Trunc(v), d2))
 7: return ct := (c1, c2)
```
### PKE.Dec（算法 7）
```
 1: u' := ModUp(Unpack(c1), d1);  v' := ModUp(Unpack(c2), d2)
 2: û' := NussNTT(u');  w := InvNussNTT(ŝ ∘ û')
 3: return m' := Decode(v' - Trunc(w))
```
### KEM.Encaps / KEM.Decaps（§1.4，仅有文字描述，规范没有算法框）
```
Encaps(pk):  m ← {0,1}^512
             (K̄, r) := G(ID(pk), m)          # G: {0,1}* → {0,1}^1024
             ct := PKE.Enc(pk, m; r)
             K  := KDF(K̄, ct);  return (ct, K)
Decaps(sk=(ŝ, pk, z), ct):
             m' := PKE.Dec(ŝ, ct)
             (K̄', r') := G(ID(pk), m')
             if PKE.Enc(pk, m'; r') = ct then K := KDF(K̄', ct)
                                         else K := KDF(z, ct)   # implicit reject
```
子模块：`NussNTT`（算法 1）先执行 Nuss，再对每个系数进行 n 点 NTT；`InvNussNTT`（算法 2）；`NussMul` â∘b̂（算法 3）按槽位进行模 (q, X^k−Y) 的朴素乘法；`Sampler` ψ_η（算法 4）在 Z[X]/(X^{km/2}+1) 上采样 CBD β_η，再模 Φ_km 约减。Hash/XOF/PRF/KDF 均使用 SM3 实例化（§1.4）；`ID: PK → {0,1}^512` 仅被要求具有“足够的最小熵”，规范未给出具体定义。

## 实现与规范的对照

已检查：`src/Amoeba128/backend/{params.h,cpapke.c,ccakem.c,hamming.c,poly.c}`（五个实例目录是通过 `-DSECURITY_LEVEL` 选择的相同副本）。KeyGen/Enc/Dec 位于 `cpapke.c`；FO 包装器位于 `ccakem.c`；Encode/Decode 位于 `hamming.c` 及 `cpapke.c` 中的 `encode_MSB`/`decode_MSB`；NTT/Nussbaumer 位于 `ntt_2s3t.c`+`zetas.c`。

抽查常量（6 项，位于 `backend/params.h`）：`RLWE_Q 3457`、`RLWE_N 288`、`RLWE_M 864`、`RLWE_ECC_N 523`、全部五个 `SECURITY_LEVEL` 分支的 `RLWE_K/ETA1/ETA2/D0/D1/D2`，以及 `RLWE_MSG_LEN = RLWE_SEED_LEN = RLWE_KEY_LEN = 64`。均与规范表 3 和 §1.3–§1.4 中 512 比特的 m/ρ/σ/r/K 一致。

一致之处：尺寸公式 (4)–(6) 直接对应 `RLWE_CPA_PK_LEN`/`CT_LEN`/`CCA_SK_LEN`；预言机克隆标签 0x00/0x01/0x02/0x04/0x08 原样出现于 `cpapke.c:198,199,217,218,219`；sk = (ŝ ‖ pk ‖ z)，|z| = 64，与公式 (6) 一致；存在隐式拒绝密钥 `KDF(z, ct)`（`ccakem.c:84-85`）。

差异：

- **(a) 实质偏差：部分重新加密比较。** `ccakem.c:17-22` 的 `cmp()` 以 `i += 4` 推进，因此 Decaps 仅验证 ct 中位置 ≡0 mod 4 的字节。§1.4 的 FO 判据要求完全相等。已在 `security_findings.md` 中登记为 `KEM-FO-PARTIAL-CIPHERTEXT-
COMPARE`（已确认）。
- **(a) 实质偏差：显式拒绝 / 解密失败预言机。** 当 `decode_ECC` 报告*检测到*双错误时，`cpapke.c:444` 返回 −1；`ccakem.c:60-62` 在派生任何密钥**之前**将其传播为 `return -1`。§1.4 和 §2.3.2 说此类密文被拒绝，但 FO^⊥ 变换要求*隐式*拒绝（`KDF(z, ct)`）。因此，调用方能够区分“ECC 无法解码”与“重新加密不匹配”。已在 `report.md` 中登记为 kem-02-6。
- **(a) 实质偏差：KeyGen 种子。** 算法 5 第 1 行独立采样 ρ 和 σ。`cpapke.c:407` 仅抽取一个 512 比特随机币；`CPAPKE_KeyGen_raw` 派生 ρ = `pseudoXOF(coin ‖ 0x00)` 和 σ = `pseudoXOF(coin ‖ 0x01)`（`cpapke.c:186-196`）。
- **(a) Encode/Decode 的内存安全。** `encode_MSB`/`decode_MSB`（`cpapke.c:165-182`）在 ℓ = 523 上每次推进 4，并访问索引 523。已登记为 `KEM-ECC-TAIL-STACK-OVERFLOW`（已确认）。
- **(b) 以临时做法解决规范歧义：`ID(pk)`。** §1.4 未定义 `ID`；`ccakem.c:13-15` 令 `ID(pk) := pk[64..127]`，即打包后经 d0 压缩的 `t` 的前 64 字节，这是截断而非哈希。看起来合理，但规范未规定。
- **(b) `G` 的实例化。** §1.4 要求 1024 比特哈希；代码对 `m ‖ ctr ‖ ID(pk)` 调用四次 SM3-256 来构造 `Kr`，其中 1 字节计数器位于 m 与 ID *之间*（`ccakem.c:41-45`）。这是计数器模式扩展，并非单个 1024 比特哈希；规范未描述这一构造。
- **(c) 表面差异。** `params.h:66` 定义 `RLWE_ECC_R 8`，与规范 §2.3.2 的 r = 10 矛盾。该常量未使用：`hamming.h:13` 定义实际使用的 `ECC_R 10`，而 `RLWE_ECC_N` 是字面值 523。对行为无影响，但该常量会误导读者。
- **构建问题（并非规范问题）。** `backend/ntt_2s3t.c` 将 `split`/`compose`/`radix2`/`radix3(inv)` 定义为没有外部定义的普通 C99 `inline`，因此在 −O2 下符号无法解析。NGCC 构建使用 `kem-02/patches/common/ntt_2s3t.c` 这一 `static
inline` 副本（见 RESULTS.md:135）。

在限定时间内未验证：`zetas.c` 的根表、相对于 §2.2.2 公式 (1)–(3) 的精确 radix-2/radix-3 蝶形调度，以及缩短扩展汉明码的 `syndrome_map`/`A_trunc` 表。
