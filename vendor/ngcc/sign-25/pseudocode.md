# sign-25 SQIsign2D2：算法概要

[English](pseudocode-en.md)

基于同源的签名：F_p2 上超奇异椭圆曲线之间的 3 轮 Σ 协议（困难性：超奇异自同态环计算 / 同源搜索），通过 Fiat–Shamir 变换实现非交互性（规范 §3.1.2）。响应同源通过重建主极化阿贝尔曲面的单个 (2^a, 2^a) 同源验证（2 维 / theta 坐标）。提交了两种签名编码：*未压缩*（§3.4）和*紧凑/压缩*（§3.5），由 `config.h` 的 `COMPRESSED` 选择。

规范：`sign-25-spec.pdf`（117 页），第 3 章（算法 3.1–3.6）和第 4 章（参数、算法 4.1）。参考代码需要 GMP（`-lgmp`）。

## 参数

素数始终为 `p = f · 2^a · 3^b − 1`，满足 `2^a ≈ 3^b ≈ √p`、`p ≡ 3 (mod 4)`（规范 §3.2.1、§4.1）。挑战空间为 `[3^b]`；`HASH` 由算法 4.1 基于 SM3 构建（规范 §4.2）。

大小单位为字节，写作 `uncompressed / compressed`（未压缩 / 压缩，每个目录构建两种版本）。**规范表 6.1 与已构建库的全部 48 个大小值一致**；`match` 表示该行全部六个数值与 `OBSERVED/sign-25.txt` 一致。声称强度（§4.2）：Level1/2/3/5 的经典强度为 128/160/256/512，量子强度为 64/80/128/256。

| 参数组（§4.2） | λ | f | a | b | HASH 实例化 | pk | sk | sig | 一致 |
|---|---|---|---|---|---|---|---|---|---|
| Level1-eff | 128 | 1 | 131 | 78 | SM3-512_124 ∘ SM3-512^∘31 | 64/65 | 488/240 | 200/168 | 是 |
| Level1-sec | 128 | 1 | 137 | 84 | SM3-512_134 | 68/69 | 521/257 | 212/178 | 是 |
| Level2-eff | 160 | 61 | 161 | 96 | SM3-512_153 ∘ SM3-512^∘255 | 80/81 | 610/298 | 248/208 | 是 |
| Level2-sec | 160 | 11 | 168 | 101 | SM3-512_161 | 84/85 | 643/315 | 260/218 | 是 |
| Level3-eff | 256 | 1 | 263 | 156 | SM3-512_248 ∘ SM3-512^∘511 | 128/129 | 976/468 | 392/326 | 是 |
| Level3-sec | 256 | 1 | 264 | 163 | SM3-512_259 | 132/133 | 1009/489 | 404/338 | 是 |
| Level5-eff | 512 | 11 | 514 | 319 | SM3-1024_506 ∘ SM3-1024^∘127 | 256/257 | 1952/936 | 776/648 | 是 |
| Level5-sec | 512 | 17 | 536 | 334 | SM3-1024_530 | 268/269 | 2046/982 | 812/678 | 是 |

## 伪代码

标记 `(C)` 的行是紧凑变体差异（算法 3.4/3.5/3.6）。

### KeyGen：规范算法 3.1（未压缩）/ 3.4（紧凑）
```
repeat sample prime N_tau < p^(1/4) until legendre(3,N_tau) = -1
(E_A, tau(P0),tau(Q0),tau(R0),tau(S0), I_tau)
     <- ImRanIso_{O_0}(N_tau, 3^b, 2^a, 2^floor(a/2), {P0,Q0,R0,S0})
pk <- (E_A);   sk <- (E_A, I_tau, N_tau, tau(P0),tau(Q0),tau(R0),tau(S0))
(C) P_A,Q_A,hint2 <- TorsionBasisToHint2(E_A,a); R_A,S_A,hint3 <- TorsionBasisToHint3(E_A,b)
    M_sk,2 <- ChangeOfBasis2^a(E_A,(tau(P0),tau(Q0)),(P_A,Q_A)); M_sk,3 likewise on 3^b
    pk <- (E_A,hint2,hint3);  sk <- (E_A,hint2,hint3,I_tau,N_tau,M_sk,2,M_sk,3)
```

### Sign：规范算法 3.2（未压缩）/ 3.5（紧凑）
```
// commitment (§3.4.1)
repeat sample prime N_psi < sqrt(p) until gcd(N_psi,6)=1
(E_com, psi(P0..S0), I_psi) <- ImRanIso_{O_0}(N_psi, 3^b, 2^a, 1, {P0,Q0,R0,S0})
R_com,S_com,hint3,com <- TorsionBasisToHint3(E_com, b)
// challenge (§3.4.2)
chl <- HASH( pk || j(E_com) || msg )                                   // Alg. 3.2 line 12
// response (§3.4.3)
E_chl,{phi(psi(P0)),phi(psi(Q0))} <- ThreeIsogenyChain(R_com+[chl]S_com, E_com, b, ...)
P_chl,Q_chl,hint2,chl <- TorsionBasisToHint2(E_chl, a)
M_com,3 <- ChangeOfBasis3^b(E_com,(psi(R0),psi(S0)),(R_com,S_com)); [c0,c1]^T <- M_com,3[1,chl]^T
I'_phi <- KernelDecomposedToIdeal(c0,c1);   J <- conj(I_tau)(I_psi ∩ I'_phi)
repeat alpha <- RandomEquivalentQuaternion(J); q <- Nrd(alpha)/Nrd(J)
       until (q odd and q <= 2^a)                                      // Alg. 3.2 lines 19-23
I_sigma <- J·conj(alpha)/Nrd(J);  d <- 2^a - q
(sigma(tau(P0)),sigma(tau(Q0))) <- [(3^b N_psi)^-1](phi(psi(P0)),phi(psi(Q0)))·M_conj(alpha)
(E_aux, phi_aux(tau(P0)),phi_aux(tau(Q0))) <- GenImRanIso_{tau,I_tau}(d, 2^a, 3^b, ...)
P_aux,Q_aux,hint2,aux <- TorsionBasisToHint2(E_aux, a)
M_aux,2 <- ChangeOfBasis2(E_aux,(phi_aux(tau(P0)),phi_aux(tau(Q0))),(P_aux,Q_aux))
(U2,V2) <- -(sigma(tau(P0)),sigma(tau(Q0)))·M_aux,2
M_ver,2 <- ChangeOfBasis2(E_chl,(P_chl,Q_chl),(U2,V2))
S <- (E_aux, M_ver,2, hint2,aux, hint2,chl)                            // Alg. 3.2 line 32
(C) push the response through Isogeny22Chain onto E_A x E_3; t,g from the Tate pairings
    t_{3^b}(T,R_chl), t_{3^b}(T,S_chl); bin <- [Montg.coeff(E_chl) > Montg.coeff(E_aux)];
    S <- (E_3, M_ver,2, t, g, bin, chl)                                // Alg. 3.5 line 47
```

### Verify（未压缩）：规范 §3.4.4 正文 + 算法 3.3
规范 §3.4.4 正文要求**五项**检查；算法 3.3 仅写出最后两项。
```
(V1) E_A and E_aux are supersingular — checked by verifying that the hint-derived bases of
     E_A[2^a], E_aux[2^a], E_chl[2^a] really span the full 2^a-torsion (§3.4.4 ¶1-2)
(V2) each hint-derived basis is a *correct* basis before it is fed to the isogeny routines
(V3) the dim-2 kernel K is a maximal isotropic subgroup (§3.4.4 ¶3, ref. to §7.5)
(V4) codomain check:  A ≅ F1 x F2 and (F1 ≅ E_A or F2 ≅ E_A)
(V5) torsion/kernel check, Alg. 3.3 lines 7-8:  Phi(0_{E_aux}, T) must be
     (0_{E_A}, *)   resp.   (*, 0_{E_A})  —  i.e. the pushed dual-challenge point of order
     3^b VANISHES in the factor isomorphic to E_A
1: R_com,S_com,hint3,com <- TorsionBasisToHint3(E_com, b)
2: E_chl, T <- ThreeIsogenyChain(R_com+[chl]S_com, E_com, b, 3)        // T = dual of phi
3: P_chl,Q_chl,hint2,chl <- TorsionBasisToHint2(E_chl, a)
4: P_aux,Q_aux,hint2,aux <- TorsionBasisToHint2(E_aux, a)
5: (U2,V2) <- (P_chl,Q_chl)·M_ver,2
6: (F1 x F2, T1) <- Isogeny22Chain((P_aux,U2),(Q_aux,V2),(0_{E_aux},T))
7: accept iff (V4) and (V5) hold, else reject
```
印出的算法 3.3 本身有缺陷/不完整，见偏差 (b)。注意此 Verify **没有**显式哈希相等检查：消息绑定仅通过 chl -> 挑战核 -> E_chl 实现，因此完全由 (V4)+(V5) 承担。

### Verify（紧凑）：规范算法 3.6
```
1: P3,Q3,hint2,E3 <- TorsionBasisToHint2(E_3, a);  (U3,V3) <- (P3,Q3)·M_ver,2
3: P_A,Q_A,hint2 <- TorsionBasisToHint2(E_A, a)
4: F1 x F2 <- Isogeny22Chain((P_A,U3),(Q_A,V3))
5-8: order F1,F2 by Montgomery coefficient;  E_chl <- F1 if bin=0 else F2
14: R_chl,S_chl,hint3,chl <- TorsionBasisToHint3(E_chl, b)
15-19: E_com <- ThreeIsogenyChain(R_chl+[t]S_chl or [t]R_chl+S_chl, E_chl, b)   // g selects
20: return  chl == HASH(pk || j(E_com) || msg)                        // explicit hash compare
```

### HASH：规范算法 4.1 / §4.2
```
H := SM3-{512|1024}, iterated n times (table above), truncated to ceil(log2 3^b) bits
cnt <- 0 (one byte); repeat chl <- H(msg||cnt), cnt++ until chl < 3^b; return chl
```

## 实现与规范对照

已检查：`sqisign/sign.c`（`protocols_sign`、`protocols_verif_internal`、`hash_to_challenge`）、`sqisign/keygen.c`、`pack.c`（`signature_from_bytes`）、`sqisign/SIG_AlgorithmInstance.c`、`ec_arithmetic/include/{ec_params,fp_constants,encoded_sizes,klpt_constants}.h`。除 Level1-eff 外，各实例的 `sign.c` 逐字节相同，因此下述验证端由 8 个参数组中的 7 个共用。除行尾和三个 `(void)found;` 语句外，Level1-eff 在受 `FINDq_num_trial` 限制的响应搜索循环中不同：仅找到短候选时递增 `count`（`sign.c:267`），其他七组每次尝试都递增（`sign.c:290`）。

抽查（6 个常量 × 全部 8 组）：`POWER_OF_2` = a、`POWER_OF_3` = b、`SECURITY_BITS` = λ、`FP2_ENCODED_BYTES`、`NWORDS_ORDER_{2,3}_BYTES`、`HASH_num_iter`。**全部与规范 §4.2 一致。** 例如 Level2-eff：`POWER_OF_2 161`、`POWER_OF_3 96`、`SECURITY_BITS 160`、`HASH_num_iter 256`（= 255+1 次 SM3-512 迭代），`LOCATION 25` 给出 128+25 = 153 位截断，准确对应 `SM3-512_153 ∘ SM3-512^∘255`；Level5-eff 为 `514/319/512`、`HASH_num_iter 128`；Level2-sec 为 `HASH_num_iter 1`。`encoded_sizes.h` 精确复现表 6.1（Level2-eff 未压缩 sig = 2·80+4·21+4 = 248）。**所有大小均无偏差。** 另有正确实现：Fiat–Shamir 结构、针对 `q` 的中止循环（奇数且 ≤ 2^a）、算法 4.1 的单字节计数器拒绝循环、紧凑验证端的哈希比较（`sign.c:1208` 的 `memcmp(out, sig->chall, …)` = 算法 3.6 第 20 行）。

差异：

- **(a) 实际偏差：缺失的验证检查。** 未压缩验证端 `protocols_verif_internal` 中，`sign.c:1104-1119` 将规范检查 **(V5)**（算法 3.3 第 7-8 行，`T1 = (0_{E_A}, *)`）实现为**反向条件**：推送后的对偶挑战点*非零*时接受（`!ec_is_zero(&T1.P1)` / `!ec_is_zero(&T1.P2)`），而规范要求为单位元。配套条件在 `sign.c:1105-1106`、`1112-1113` 被注释掉，第二/第三扭点从未推送（`sign.c:1082-1097`）。只剩 (V4)：`j(E_A) == j(codomain.E1 or .E2)`。该检查缺失使 `SQISign2Dsquare-Level2-eff_uncompressed` 成为密码学失败项（`security_findings.md` / `RESULTS.md` 中已知问题 LH-SIGN-25-001/002：修改消息仍接受，部分密钥对接受全零签名）。共用 `sign.c` 的其他 6 个未压缩实例也编译相同缺陷代码；它们恰好拒绝抽样伪造，因此缺陷是潜伏而非不存在。
- **(a) 实际偏差。** 规范检查 **(V1)-(V3)**（通过完整 2^a 扭结构验证 E_A/E_aux 超奇异性、基正确性、2 维核最大各向同性）在未压缩验证端没有对应：`ec_curve_to_basis_2f_from_hint` 结果直接进入 `theta_chain_comput_strategy`（`sign.c:1057-1080`），没有阶或各向同性测试。仅有的阶断言位于 `#if _DEBUG`（`sign.c:1053-1055`），`sign.c:1033-1035` 的结构 `assert` 被提交自身的 `-DNDEBUG` 禁用。
- **(a) 实际偏差（输入验证）。** `pack.c:295+` 的 `signature_from_bytes` 解码固定大小字段，不检查范围或有效性，因此全零缓冲区得到语法有效的签名；`SIG_AlgorithmInstance.c:63-64` 还丢弃 `pk_len_bytes` / `sn_len_bytes`。
- **(b) 规范不完整。** 未压缩签名内容有三种描述（§3.4.4、算法 3.2 第 32 行、§3.5）。代码使用 `(E_aux, E_com, M_ver,2, hint_aux,
  hint_com[2], hint_chall)` = 2·FP2 + 4·word + 4 字节，即传输 `E_com` 而*非* `chl`，与 §3.5 和表 6.1 一致，但不符合 §3.4.4。印出的算法 3.3 还存在缺陷：第 7 行 `if` 体为空（无 `return`）、`E1/E2` 与 `F1/F2` 不一致、输入列表 `(E_com, K_cha, E_aux, M_ver,2)` 既不符合 §3.4.4 也不符合 §3.5。
- **(c) 形式差异。** `hash_to_challenge`（`sign.c:312-353`）吸收 `j(E_com) || j(E_A) || msg || cnt`，即承诺在公钥之前；算法 3.2 第 12 行写作 `HASH(pk || j(E_com) || msg)`。字段相同，顺序不同。

覆盖限制（受时间限制，未构建或执行）：未逐行对照第 2 和第 7 章检查 2 维核（`theta_isogenies.c`、`hd.c`）、`ImRanIso`/`GenImRanIso`、四元数层（`klptx.c`、`lattice.c`）及紧凑签名端，也未检查预计算表（`quaternion_data.c`、`torsion_constants.c`、策略）。
