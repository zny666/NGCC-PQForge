# sign-27 SQIsignTriangle：算法概要

[English](pseudocode-en.md)

定义在 Fp² 上超奇异曲线的同源签名，p = c·2^f − 1。通过 Fiat–Shamir 实现非交互性的 Σ 协议，响应同源 φrsp 从不在 1 维计算，而是利用 Kani 引理表示为 2 维 (2^ersp) 同源 Φ : Epk × Eaux → E1 × E2，验证端从分裂的余域中恢复承诺曲线 Ecom。“三角形”指图 4（§4.1）的 (E0, Epk, Ecom) 图。困难性：超奇异自同态环 / Deuring 问题；安全性在提示辅助的弱 HVZK + FSwA 框架中论证（§6）。

规范：`sign-27-spec.pdf`（63 页），§4（算法 4.1–4.3）、§7.2（参数组，表 8）、§7.3（大小，表 9）。

## 参数

| 参数 | lvl1 | lvl2 | lvl5 | lvl6 | 含义 |
|---|---|---|---|---|---|
| λ | 128 | 160 | 256 | 512 | 安全等级（表 8） |
| p | 5·2^248 − 1 | 9·2^309 − 1 | 27·2^500 − 1 | 113·2^1016 − 1 | 基础域素数，p = c·2^f − 1 |
| f | 248 | 309 | 500 | 1016 | p+1 的 2 进赋值；完整 2^f 扭结构 |
| ⌈log2 p⌉ | 251 | 313 | 505 | 1023 | |
| Fp 字节数 | 32 | 40 | 64 | 128 | |
| Dmix | 素数，≈ 2^{4λ} | ← | ← | ← | 秘密理想范数（§4.1） |
| 挑战字节数 | 8 | 10 | 16 | 32 | 每个候选 λ/2 位（§7.2） |
| 辅助基系数 / q 字节数 | 28 | 35 | 56 | 112 | 表 9 |
| 声称的安全性 | 128 | 160 | 256 | 512 | 位（规范自身声明） |

构建标签 lvl1/lvl2/lvl5/lvl6 分别映射至 λ = 128/160/256/512（通过 `SQISIGNTRIANGLE_Q_BYTES` = 28/35/56/112 与表 9 一致确认）。

大小（字节），规范（§7.3 表 9）与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| SQIsignTriangle_lvl1 (λ=128) | 65 | 65 | 353 | 353 | 204 | 204 | 是 |
| SQIsignTriangle_lvl2 (λ=160) | 81 | 81 | 437 | 437 | 255 | 255 | 是 |
| SQIsignTriangle_lvl5 (λ=256) | 129 | 129 | 701 | 701 | 408 | 408 | 是 |
| SQIsignTriangle_lvl6 (λ=512) | 257 | 257 | 1409 | 1409 | 816 | 816 | 是 |

全部十二个数值一致。pk = ⌈2·Fp 字节数⌉ + 1 字节提示；sig = A_Eaux（2·Fp）+ 4 个基系数 + q。

## 伪代码

### KeyGen：算法 4.1（§4.2）
```
loop:
  Isk <- RandomIdealGivenNorm(Dmix, True)         // random left O0-ideal, prime norm Dmix
  repeat:
     Isk <- RandomEquivalentPrimeIdeal(Isk)       // shrink the norm; may fail
  until Isk != False
  (Epk, φsk(P0), φsk(Q0)) <- IdealToIsogeny(Isk)  // Qlapoti, §2.4.2
  (Ppk, Qpk, hint_pk) <- TorsionBasisToHint(Epk, 2^f)   // deterministic basis + hint
  Msk <- ChangeOfBasis(Epk, (φsk(P0), φsk(Q0)), (Ppk, Qpk))
         //  Msk · (φsk(P0), φsk(Q0))^T = (Ppk, Qpk)^T
  sk <- (Isk, Msk)                 // plus the torsion-point data, per §4.2 prose
  pk <- (Epk, hint_pk)
  return (sk, pk)
```

### Sign：算法 4.2（§4.3）
```
parse sk = (Isk, Msk);  parse pk = (Epk, hint_pk, Ppk, Qpk)
// commitment (described in §4.3 prose; the numbered box omits these lines):
Icom <- RandomIdealGivenNorm(Dmix, True);  Icom <- RandomEquivalentPrimeIdeal(Icom)
(Ecom, φcom(P0), φcom(Q0)) <- IdealToIsogeny(Icom)
// challenge:
(c1, c2) <- hash(Epk || msg || Ecom)            // c1 prime, c1 ≡ 3 mod 4; |ci| = λ/2 bits
// response:
I_rsp^(1) <- Isk · Icom
I_rsp     <- EquivalentSpecialIdeal(I_rsp^(1), c1, c2)   // norm q with q ≡ c2 (mod c1)
q     <- n(I_rsp)
ersp  <- ceil(log2 q)
I_aux^(1) <- RandomIdealGivenNorm(2^ersp − q, False)      // Kani complement
I_aux <- (Isk · I_rsp) ∩ I_aux^(1)
(Eaux, P'aux, Q'aux) <- IdealToIsogeny(I_aux)
(Paux, Qaux) <- Msk · (P'aux, Q'aux)
return σ <- (Eaux, Paux, Qaux, q)
```

### Verify：算法 4.3（§4.4）
```
parse pk = (Epk, hint_pk);  parse σ = (Eaux, Paux, Qaux, q)
check Epk supersingular, else return False
check Eaux supersingular, else return False        // box says "Esig", undefined; see below
(Ppk, Qpk) <- TorsionBasisFromHint(Epk, 2^f, hint_pk)
ersp <- ceil(log2 q);   cff <- 2^{f − ersp}
(Ppk, Qpk) <- [cff](Ppk, Qpk);   (Paux, Qaux) <- [cff](Paux, Qaux)
(F1 × F2, _) <- Isogeny22Chain( ([q]Ppk, Paux), ([q]Qpk, Qaux) )
       // the 2^ersp-isogeny Φ : Epk × Eaux -> F1 × F2 of Kani's lemma
(c1, c2) <- hash(Epk || msg || Ecom)   where Ecom is the recovered F1 (or F2)
check q ≡ c2 (mod c1), else return False
return (F1 = Ecom) or (F2 = Ecom)
```

### 哈希 / 挑战推导（§7.2）
```
hash_to_challenge_prime_with_pk_j(j(Epk), j(Ecom), msg):
  absorb enc(j(Epk)) || enc(j(Ecom)) || msg into incremental SHAKE256
  squeeze one block, split into two λ/2-bit candidates
  c1 <- the first candidate that is ≡ 3 (mod 4) and passes 40 Miller-Rabin rounds
  c2 <- the other half of the same SHAKE256 block
```
注意：已构建库**不**使用 Keccak。根据 Makefile，随附 `common/generic/fips202.c` 被候选基于 `auxfunc.c` 的 SM3/伪 XOF 适配器替换，因此此处编译的并非 §7.2 的“SHAKE256”。这是 ICCS 测试框架替换，而非提交自身代码的缺陷。

## 实现与规范对照

已检查内容。Makefile 构建 `Implementations/Reference_Implementation/SQIsignTriangle_lvlN/sqisigntriangle/src`，使用 `SVARIANT_S=lvlN`。已阅读 `verification/ref/lvlx/verify.c`（完整 `new_protocols_verify`）、`verification/ref/lvlx/encode_verification.c`（密钥/签名编解码器）、`sqisign.c`（API 层）及各等级 `precomp/ref/lvlN/include/encoded_sizes.h`。

一致项。
- `new_protocols_verify` 忠实实现算法 4.3，包括两个超奇异性/曲线有效性检查（`ec_curve_verify_A`、`ec_curve_init_from_A`）、`[cff]` 余因子缩放、`theta_chain_compute_and_eval_verify` 的 (2^ersp,2^ersp) 链，以及 `q ≡ c2 (mod c1)` 同余。
- 实际比规范算法框*更严格*：还拒绝 q ≤ 0、偶数 q，以及 [3, TORSION_EVEN_POWER] 外的 ersp，并在构建核前测试两个 2^ersp 基的精确阶（`test_basis_order_twof`）；这些检查规范未提及。
- 参数抽查（各等级 5 个常量）：`SQISIGNTRIANGLE_Q_BYTES` 和 `SQISIGNTRIANGLE_BASIS_COEFF_BYTES` = 28/35/56/112，与表 9“辅助基系数”和“q 字节数”列一致；`PUBLICKEY_BYTES` 65/81/129/257 = 2·(Fp 字节数) + 1 字节提示，Fp 字节数为表 8 的 32/40/64/128；`NEW_SIGNATURE_BYTES` 204/255/408/816 = 2·Fp + 4·coeff + q_bytes。`SECRETKEY_BYTES` 353/437/701/1409 与表 9 完全一致。

**偏差 1（实际偏差，全部四个等级；已知）：验证端对畸形签名中止进程，而非拒绝。** `new_signature_from_bytes()` 在 `new_protocols_verify()` *之前*调用（`.../sqisigntriangle/src/sqisign.c:76` 和 `:108`），其辅助函数 `compressed_aux_basis_from_bytes()` 根据攻击者提供的 q 计算 `e_rsp = ibz_bitsize(q)`，然后执行 `.../verification/ref/lvlx/encode_verification.c:216`：
```
assert(e_rsp >= 3 && e_rsp <= TORSION_EVEN_POWER);
```
全零签名的 q = 0，因此 e_rsp = 0，触发断言，以 SIGABRT（退出 −6）中止进程，已在 `security_findings.md` 对 lvl1/lvl2/lvl5/lvl6 复现。同一函数还有三个未保护的 `ec_biscalar_mul` 断言 `assert(ok)`（:226、:228、:235）和 `assert(valid_curve)`（:220）。`sign-27/Makefile` 第 63 行**未**定义 `NDEBUG`，因此这些断言在已构建库中有效；使用 `-DNDEBUG` 则会直接以 `TORSION_EVEN_POWER - 0` 进入 `ec_dbl_iter_basis`，同样不能确认安全。规范未给出显式解码/验证契约：算法 4.3 第 3–4 行仅要求两个超奇异性检查，第 7 行要求同余；§7.3 纯粹从编码器角度描述序列化（“用四个标量系数序列化辅助基，并用同样短的长度序列化 q”）。§4.4 和 §7.3 均未规定验证端对超范围 q 的行为。分类：(a) 实际实现缺陷（`verify.c:19-24` 有正确拒绝逻辑，但解码器先中止，无法到达），叠加 (b) 规范缺口：未规定规范解码要求。

**偏差 2（规范缺陷，表述问题）：算法 4.3 存在循环依赖。** 第 6 行计算 `c1, c2 <- hash(Epk || msg || Ecom)`，但 Ecom 不属于 σ，直到第 12 行才作为 F1 或 F2 产生；同样第 7 行在 Ecom 存在前检查同余。§7.2 说明正确顺序（“验证从恢复的承诺曲线重新计算相同挑战，并检查此同余”），`verify.c:65-75` 实现该顺序：先运行 2 维链，再对 `codomain.E1` 哈希，同余失败则改用 `codomain.E2` 重试。分类：(b) 规范表述错误；实现采用正确解读。

**偏差 3（规范缺陷，轻微）。** 算法 4.3 第 4 行检查“Esig”是否超奇异；规范任何位置都未定义 Esig。从代码看它是 Eaux。算法 4.2 的编号框同样遗漏自身 §4.3 正文规定的承诺步骤（Icom、φcom、Ecom），因此框内第 3 行的 `Ecom` 未定义。算法 4.2 还重复 `return`（第 12 和 13 行）。分类：(b) 规范疏漏，不影响实现。

**偏差 4（轻微，sk 内容）。** §4.2 结尾为“私钥 sk = (Isk, Msk)”，但同段又说明 (φsk(P0), φsk(Q0))“存储在私钥 sk 中”。353 字节编码必然包含理想和矩阵以外的内容。分类：(b) 规范歧义；大小列仍一致，因此表 9 测量的就是提交编码。

未验证。未对照规范检查 `EquivalentSpecialIdeal`、`Qlapoti` 或 theta (2,2) 链算术，涉及数千行，超出时间预算。未运行代码；上述崩溃引用自 `security_findings.md`，并通过阅读断言位置确认。已阅读 §7.3 基于 `ec_dlog_2_tate` 的基压缩，但未交叉验证单射性，因此规范编码/SUF 问题仍待解决。
