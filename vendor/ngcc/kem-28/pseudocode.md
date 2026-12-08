# kem-28 OAEP-NTRU：算法概述

[English](pseudocode-en.md)

NTRU 格 KEM，其突出特点是**不使用** FO 变换。它采用提交方自己的 **OAEP†** 变换（§3.3.2）：一轮类 OAEP 填充，其中“陷门单射函数”是 NTRU 映射 F(x1, x2) = h·x1 + x2，随机值 x2 = e *直接*输入 F（没有第二个哈希 H′，因此没有 Feistel 轮）；消息用**半广义一次一密（SOTP）**而非群加法填充；CCA 有效性由密文携带的显式认证值 σ = H_pk(x1, x2) 保证，而非重加密。安全性依赖 R = Z_q[X]/(X^n − X^{n/2} + 1) 上的 NTRU 与 Ring-LWE。

规范：`kem-28-spec.pdf`（48 页，英文），§2.2（算法 1–10）、§3.3（OAEP† 变换，图 2、4），参数见 §3.5 表 1，大小见表 4。

## 参数

| 参数 | OAEP-NTRU-648 | OAEP-NTRU-1296 | OAEP-NTRU-2592 | 含义 |
|---|---|---|---|---|
| n | 648 | 1296 | 2592 | 环次数，R = Z_q[X]/(X^n − X^{n/2} + 1) |
| q | 7129 | 17497 | 28513 | 模数（⌈log2 q⌉ = 13、15、15） |
| \|k\| | 32 | 32 | 64 | 封装密钥字节数 |
| λ | 128 | 256 | 512 | 目标经典安全性 |
| λ/4 (= \|σ\| = \|pkDigest\|) | 32 | 64 | 128 | 认证值字节数 |
| plen = ⌈log2 q⌉·n/8 | 1053 | 2430 | 4860 | 序列化多项式字节数 |
| (d, L3, L2) | (3, 3, 2) | (2, 4, 2) | (3, 3, 4) | NTT 层配置 |
| 正确性误差 | 2^−159 | 2^−978 | 2^−652 | 规范的 DFR |
| 声称的安全性 | ≥128 经典 / ≥80 量子 | ≥256 / ≥128 | ≥512 / ≥256 | 位（表 1；表 2 给出 144/138、273/254、512/468） |

尺寸（字节），规范（表 4）与构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| OAEP-NTRU-648 | 1053 | 1053 | 2138 | 2138 | 1085 | 1085 | 32 | 32 | 是 |
| OAEP-NTRU-1296 | 2430 | 2430 | 4924 | 4924 | 2494 | 2494 | 32 | 32 | 是 |
| OAEP-NTRU-2592 | 4860 | 4860 | 9848 | 9848 | 4988 | 4988 | 64 | 64 | 是 |

**ct − pk 的 32 / 64 / 128 字节开销恰为 OAEP† 认证值 σ**，长度为 λ/4 字节（= 2λ 位）：ct = EncodePoly(c) ‖ σ，因此 ct = plen + λ/4。同理 sk = EncodePoly(f̂) ‖ EncodePoly(ĥ⁻¹) ‖ pkDigest(pk) = 2·plen + λ/4，这解释了 sk ≈ 2·pk + λ/4。

## OAEP† 填充组合（突出特点）

这**不是** RSA-OAEP：没有 MGF1，没有 lHash/标签，没有 PS‖0x01‖M 字节布局，而且规范 §3.3.2 明说“我们的 OAEP† **不在 m 中填充**”。经典 OAEP 的两轮 Feistel `x1 := G(r) + m ; x2 := H′(x1) + r ; ct := F(x1,x2)` 被替换为：

```
x2  := e                       <-$ CBD1(n/4 random bytes)      // fed to F directly; H' removed
r   := G(x2)                   = XOF(0x01 ‖ EncodePolyShort(e), n/4)   // n/4 mask bytes
x1  := SOTPEncode(m, r)                                        // replaces "G(r) + m"
c   := F(x1, x2) = h·x1 + x2
σ   := H_pk(x1, x2) = XOF(0x05 ‖ pkDigest(pk) ‖ x1 ‖ x2, λ/4 + |k|)[0 : λ/4]
k   :=                                          same XOF output [λ/4 : λ/4+|k|]
ct  := (c, σ)
```

真正的填充是 SOTP（算法 4 / 算法 5，图 2），即先掩蔽再 CBD 编码，而非先掩蔽再拼接：

```
SOTPEncode(m ∈ B^{n/8}, r ∈ B^{n/4}) -> s ∈ {-1,0,1}^n :        // Algorithm 4
    tmp := ( r[0 : n/8-1] XOR m ) ‖ r[n/8 : n/4-1]              // first half masks m,
    s   := CBD1(tmp)                                            //   second half is the "-r2" part
    // equivalently (Fig. 2): s[i] = (m[i] XOR r1[i]) - r2[i] over Z, bitwise

SOTPDecodeCheck(y ∈ Z^n, r ∈ B^{n/4}) :                         // Algorithm 5
    t := BytesToBits(r)
    u[i] := y[i] + t[i + n]           for i = 0..n-1            // add back r2
    if u ∉ {0,1}^n : return ⊥                                   // the CCA validity check
    else m[i] = u[i] XOR t[i] ; return ⊤
```

因此 OAEP† 的“填充检查”*不是*冗余字段，而是检查移除掩码的 r2 半部后每个系数均在 {0,1}。加上 σ 相等检查，就是全部拒绝机制；Decap 任何位置都没有重加密。

**在 KEM 中（而非带部分消息恢复的 PKE 模式），填充消息为全零串**：算法 2 第 1 行设 m := 0^{n/8}。因此所有密文熵都来自 e；SOTPEncode 退化为 s = CBD1(r)，其中 r = G(e)。

## 伪代码

### KeyGen — 算法 1（§2.2）
```
repeat  f' <-$ B^{n/4}; f' := CBD1(f'); f := 3·f' + 1; f_hat := NTT(f)  until f invertible in R
repeat  g' <-$ B^{n/4}; g' := CBD1(g'); g := 3·g';     g_hat := NTT(g)  until g invertible in R
h_hat := g_hat · f_hat^{-1}
pk := EncodePoly(h_hat)
sk := EncodePoly(f_hat) ‖ EncodePoly(h_hat^{-1}) ‖ pkDigest(pk)
```

### Encap — 算法 2
```
m  := 0^{n/8}                                  // KEM mode: no message
e' <-$ B^{n/4};  e := CBD1(e')                 // x2, the "randomness" fed straight to F
h_hat := DecodePoly(pk)
e  := EncodePolyShort(e)
r  := G(e)                                     // XOF(0x01 ‖ e, n/4)
s  := SOTPEncode(m, r);  s := EncodePolyShort(s)   // x1
s_hat := NTT(s); e_hat := NTT(e)
c  := h_hat ⊙ s_hat − e_hat                    // SEE DISCREPANCY BELOW: impl computes "+"
(σ, k) := H( pkDigest(pk) ‖ s ‖ e )            // XOF(0x05 ‖ ·, λ/4 + |k|)
ct := EncodePoly(c) ‖ σ
return (ct, k)
```

### Decap — 算法 3
```
c_hat    := DecodePoly(ct[0 : plen-1])
f_hat    := DecodePoly(sk[0 : plen-1]);  h_inv := DecodePoly(sk[plen : 2plen-1])
e        := InvNTT(c_hat ⊙ f_hat) mod 3        // g ≡ 0, f ≡ 1 (mod 3)  =>  recovers e
e_hat    := NTT(e)
s_hat    := h_inv ⊙ (c_hat − e_hat)
s        := InvNTT(s_hat)
if s ∉ {-1,0,1}^n : return ⊥                   // short-polynomial check
d        := sk[2plen : 2plen + λ/4 - 1]        // cached pkDigest(pk)
s := EncodePolyShort(s);  e := EncodePolyShort(e)
(σ', k') := H(d ‖ s ‖ e)
if σ' ≠ σ  or  SOTPDecodeCheck(s, G(e)) = ⊥ : return ⊥
else return k'
```

哈希（算法 8–10）：`pkDigest = HASH(0x00 ‖ pk)` → λ/4 字节；`G = XOF(0x01 ‖ ·, n/4)`；`H = XOF(0x05 ‖ ·, λ/4 + |k|)`。使用 NGCC/ICCS 库实例化：SM3 / `pseudohash` 与 `pseudoXOF`（KDF-SM3）。

## 实现与规范的对照

已检查（按 `kem-28/Makefile` 构建的源码：`Implementations/Reference_Implementation/<inst>/` 中的 `KEM_AlgorithmInstance.c`、`poly.c`、`ntt.c`、`symmetric.c`、`auxfunc.c`、`drng.c`）。`kem_keygen/kem_enc/
kem_dec` 实现算法 1–3；`poly_sotp` / `poly_sotp_inv`（`poly.c:284`、`poly.c:314`）实现算法 4、5；`symmetric.c` 实现三个哈希。

一致之处：
- `params.h` 完全重现表 1（n、q = 648/7129、1296/17497、2592/28513），推导大小符号化遵循规范公式：`SECRETKEYBYTES = (POLYBYTES << 1) + SYMBYTES`、`CIPHERTEXTBYTES = POLYBYTES +
  SYMBYTES`，其中 `SYMBYTES` = 32/64/128 = λ/4，`SSBYTES` = 32/32/64 = |k|。全部十二个大小值与实测及表 4 一致。
- OAEP† 填充按规范精确实现。`poly_sotp` 仅向前 n/8 字节异或掩码，并将拼接结果传入 `poly_cbd1`（`poly.c:284-300`），逐字符合算法 4 第 1 行。
- `poly_sotp_inv`（`poly.c:314-395`）实现算法 5 检查，且为**常量时间**：对全部 n 个系数累积 `r |= coeff + maskbit`，再以 `r = r >> 1; r = (-(uint64_t)r) >> 63` 折叠，没有数据相关分支。三个循环块按 `poly_cbd1`（`poly.c:133-180`）相同的交错顺序覆盖系数 0–511、512–639、640–647，因此全部 648/1296/2592 系数均被检查；已验证索引算术完整覆盖范围，无遗漏。
- 域分离前缀与算法 8–10 一致：pkDigest 的 `data` 初始值为 `{0x0}`，G 为 `{0x1}`，H 为 `{0x5}`（OAEP-NTRU-648 的 `symmetric.c:7, 19, 32`）；H 输出拆为 σ = 前 λ/4 字节，k = 后 |k| 字节（`KEM_AlgorithmInstance.c:144-145`），与 `KeyConfirmation_BYTES =
  SSBYTES + SYMBYTES` 一致。
- pkDigest 输出宽度按规范依赖级别：648 用 `sm3hash(256,…)`，1296 用 `pseudohash(512,…)`，2592 用 `pseudohash(1024,…)`（三目录的 `symmetric.c:14`、`:14`、`:16`），= 32/64/128 字节 = λ/4。
- Decap **没有重加密**，符合 §3.3.2 声明；只有短多项式范围检查、`poly_sotp_inv` 与 σ 比较。

差异：
- **(a) 规范算法 2 的符号错误。** 算法 2 第 11 行写 `c := ĥ ⊙ ŝ − ê`。实现计算 `c = h·s + e`：`poly_basemul_add(&p_c, &p_h, &p_s, &p_t)`（`KEM_AlgorithmInstance.c:137`）实际为 `r = a*b + c`（`ntt.c:424-432`、`poly.c:515-522`）。**加号**才自洽：算法 3 第 4 行通过 `InvNTT(ĉ⊙f̂) mod 3` 恢复 e，只有 c = h·s + e 时等于 +e（因为 g ≡ 0、f ≡ 1 mod 3），随后算法 3 第 6 行的 `ĥinv ⊙ (ĉ − ê)` 得到 s。若采用规范减号，第 4 步恢复 −e，第 14 步重算的 σ 永不可能匹配 Encap 第 12 步产生的值。因此算法 2 第 11 行减号是规范笔误，实现正确；但按当前书写规范并不描述一个可用方案。
- **(a) 拒绝时仍写共享秘密。** 算法 3 在任一检查失败时返回 ⊥。`kem_dec` 却总在返回非零 `fail` 码前执行 `memcpy(ss, sigma + NTRUOAEP_SYMBYTES, NTRUOAEP_SSBYTES)`（OAEP-NTRU-648 的 `KEM_AlgorithmInstance.c:205-209`，-1296 的 `:252-256`，-2592 的 `:231-236`）。`fail` 是 `int8_t`，对标签字节累积 `ct[i] ^ sigma[i]`，因此返回码是标签差异的逐字节按位或，而非 0/1 标记（kem-28-2）。写入值为 k′ = H(d ‖ s ‖ e)，其中 s、e 是用私钥解密收到主体的结果，d 从私钥读取（`KEM_AlgorithmInstance.c:195`）。d 是密钥生成存入的公钥摘要（`hash_f(sk + 2 * NTRUOAEP_POLYBYTES, pk)`，`:90`；封装在 `:135` 从 pk 重算），因此 k′ 的秘密性仅来自 s 和 e。若诚实密文主体带错误标签，s、e 是发送方值，缓冲区保存诚实共享秘密，即使调用被拒绝；自行构建主体的参与方已知 s、e，不会获得新信息。因此不检查返回码就读取输出缓冲区的调用者会使用算法 3 不予提供的密钥。规范未指导 ⊥ 时写什么，至少是规范缺口；若 API 在 ⊥ 时仍须填缓冲区，安全解释应为隐式拒绝（从秘密派生伪随机值）。
- **（轻微，非常量时间）** 短多项式检查使用短路 `||`：`fail |= (p_s.coeffs[i] > 1 || p_s.coeffs[i] < -1)`（`KEM_AlgorithmInstance.c:184`）。`fail` 在整个循环累积，所以没有提前退出，但逐系数比较依赖编译器，可能产生分支。
- **（外观问题）** `poly.c:297-298` 残留中文开发者注释，询问是否已更新为“带减法的新版本”，就在上述符号问题旁边。

未验证：表 1 的 NTT/InvNTT 层配置 (d, L3, L2) 与 `ntt.c` 的对应；`EncodePoly13/15` 位打包例程（算法 11–14）仅确认 `POLYBYTES` = ⌈log2 q⌉·n/8；§3.4/§5.3 的正确性误差与 lattice-estimator 数值。未执行库；KAT 符合性见 `kem-28/security_findings.md` 与 `RESULTS.md`。
