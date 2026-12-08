# kem-31 QIMEN-PIKE：算法概述

[English](pseudocode-en.md)

POKÉ/PIKE 系列的基于同源的 KEM，构建于 SQIsign 代码库。IND-CPA PKE 是超奇异曲线上的 ElGamal 风格方案：密钥生成产生次数为 `q(2^{a−2} − q)` 的秘密同源 `φ: E_0 → E_A`（KLPT + 理想到同源），加密将随机奇数次同源 `ψ` 同时推经 `E_0` 与 `E_A`，共享掩码从 D 扭子中的 **Tate 配对**值 `tr(w_0^{η_D ζ_D})` 派生。解密从传输的 2^a 扭子重建 **theta 模型中的 (2,2) 同源链**，恢复配对值。IND-CCA2 KEM 是带隐式拒绝的 Fujisaki–Okamoto 变换。

规范：`kem-31-spec.pdf`（120 页），§3.2（算法 9–11，PKE）、§3.3（算法 12–15，KEM）、第 4 章（压缩：算法 20–22）、第 5 章（参数）、表 7.1（大小）、第 9 章（失败分析）。

**本候选仅通过阅读源码审查。** 已记录（RESULTS.md、`security_findings.md`）所有固定长度密文变异与全零密文都会使其 `abort()`，因此此处未向其输入任何构造数据。

## 参数

`par = (λ, p, a, C1, C2, D)`，其中 `C = C1 C2`、`p + 1 = 2^a C1 D`、`C2 | p − 1`、`λ = 2λ_q`。`E_0: y² = x³ + x`。仅构建**压缩**变体（`ENABLE_COMPRESSED=ON`），提交 KAT 也用此变体。

| 参数 | NGCC-1 | NGCC-2 | NGCC-3 | 含义 |
|---|---|---|---|---|
| λ (= 2λ_q) | 160 | 256 | 512 | 内部安全参数 |
| ⌈log2 p⌉ | 479 | 765 | 1534 | 素数大小 |
| a | 162 | 260 | 514 | 2 幂扭子指数 |
| C1 | 3^5·7^46 | 3·5^69 | 5·7^60 | 奇数“加侧”扭子 |
| C2 | 11^55 | 7^125 | 11^247 | 奇数“减侧”扭子 |
| D | 0xa9884…bcbcaf（约 180 位） | 0x5239d…5ad7（约 347 位） | 0x7827d…3ef（约 697 位） | 配对扭子 |
| `FP_ENCODED_BYTES` | 64 | 96 | 192 | Fp 槽（规范 `B_p^enc`） |
| 共享秘密 | 32 | 32 | 64 | `PIKE_COMPRESSED_SHARED_SECRET_BYTES` |
| 声称的安全性 | 128 (λ_q = 80) | 256 (λ_q = 128) | 512 (λ_q = 256) | 比特 |

大小（字节），规范表 7.1（“压缩”列，第 54 页）与构建后的参考库（实测）对比：ct 一致，**pk 和 sk 不一致**：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| NGCC-1 | 405 | **389** | 488 | **472** | 602 | 602 | 32 | **否（−16）** |
| NGCC-2 | 595 | **592** | 737 | **734** | 882 | 882 | 32 | **否（−3）** |
| NGCC-3 | 1201 | **1198** | 1500 | **1497** | 1746 | 1746 | 64 | **否（−3）** |

提交自身的 `Test_Vectors/KAT_KEM_NGCC-*.txt` 与*实现*一致（`PK_Len = 389 / SK_Len = 472 / CT_Len = 602`、`1198 / 1497 / 1746`），因此错误在规范表 7.1，而非构建。表 1.1（第 7 页）重复该错误值（“QIMEN-PIKE (NGCC-2)：595 字节公钥”）。

## 伪代码

### PKE.KeyGen（规范算法 9）
```
 1  (q, E_A, (P'_A,Q'_A), (R'_A,S'_A), X'_A) <- CoreKeyGenIso(pp)
      # KLPT: an ideal of norm q(2^{a-2} - q); IdealToIsogeny gives phi: E_0 -> E_A
      # with the images of the 2^a-, C- and D-torsion bases
 2  alpha2, beta2 <- (Z/2^{a-2}Z)^x ;  gamma <- (Z/CZ)^x ;  delta_D <- (Z/DZ)^x
 3  P_A, Q_A  <- [alpha2] P'_A, [beta2] Q'_A          # mask the 2^a-torsion
 4  R_A, S_A  <- [gamma] R'_A, [gamma] S'_A           # mask the C-torsion
 5  X_A       <- [delta_D] X'_A                       # mask the D-torsion
 6  sk <- (q, alpha2, beta2, delta_D)
 7  pk <- (E_A, (P_A,Q_A), (R_A,S_A), X_A)
```

### PKE.Encrypt（规范算法 10）
```
 1  r <- Z/CZ ;  omega2 <- (Z/2^a Z)^x ;  eta_D, zeta_D <- (Z/DZ)^x
 2  w'  <- w_0^{eta_D * zeta_D}                        # w_0 = t_D(X_0, Y_0)
 3  pad <- H(KDF || tr(w'))                            # trace kills the +-1 ambiguity
 4  E_B , (P'_B ,Q'_B ,Y'_B ) <- OddIsogenyChain(E_0, R_0 + [r]S_0, C, (P_0,Q_0,Y_0))
 5  E_AB, (P'_AB,Q'_AB,X'_AB) <- OddIsogenyChain(E_A, R_A + [r]S_A, C, (P_A,Q_A,X_A))
 6  P_B ,Q_B ,Y_B  <- [omega2]P'_B , [omega2^{-1} mod 2^a]Q'_B , [eta_D ]Y'_B
 7  P_AB,Q_AB,X_AB <- [omega2]P'_AB, [omega2^{-1} mod 2^a]Q'_AB, [zeta_D]X'_AB
 8  c  <- pad XOR msg
 9  ct <- (E_B, P_B, Q_B, Y_B, E_AB, P_AB, Q_AB, X_AB, c)
```

### PKE.Decrypt（规范算法 11）— “解码”步骤
```
 1  P~_B  <- [-q]P_B ,             Q~_B  <- [-q]Q_B
 2  P~_AB <- [alpha2^{-1} mod 2^a]P_AB,  Q~_AB <- [beta2^{-1} mod 2^a]Q_AB
 3  E_M, _, (Y_M,_), (X_M,_)
        <- Isogeny22Chain( (P~_B,P~_AB), (Q~_B,Q~_AB), [(Y_B,0),(0,X_AB)] )
 4  t <- ( q (2^{a-2} - q) C delta_D )^{-1} mod D
 5  w <- TateOdd(E_M, D, X_M, Y_M, X_M - Y_M)
 6  w' <- w^t
 7  pad~ <- H(KDF || tr(w'))
 8  return pad~ XOR c
```

### KEM（规范算法 12–15）
```
KeyGen:  z <- {0,1}^{2*lambda}
         (pk, sk0) <- PKE.KeyGen()
         hpk <- Hpk(pk)
         sk  <- (sk0 || pk || hpk || z)

Encaps:  m <- {0,1}^{2*lambda}
         hpk     <- Hpk(pk)
         (Kbar, rho) <- G(m || hpk)
         ct <- Enc.Det(pk, m, rho)          # DeriveCoins(rho) -> (r3, omega2, eta_D, zeta_D)
         K  <- KDF(Kbar || Hct(ct))

Decaps:  try   m' <- PKE.Decrypt(ct, sk0)
         catch return KDF(z || Hct(ct))                     # exception -> implicit reject
         (Kbar', rho') <- G(m' || hpk)
         ct' <- Enc.Det(pk, m', rho')
         if ct == ct' return KDF(Kbar' || Hct(ct))
         else         return KDF(z      || Hct(ct))
```
§3.1.2 要求域分离：“密钥派生查询应写作 `H(KDF | ·)`”，§3.3.1 定义四个独立函数 `Hpk`、`Hct`、`G`、`KDF`。`DeriveCoins` 将 ρ 展开为字节流并**拒绝采样**，直到值落入 `Z/CZ`、`(Z/2^a Z)^×`、`(Z/DZ)^×`、`(Z/DZ)^×`。

## 实现与规范的对照

构建目录：一个共用 CMake 源码目录（`Implementations/Implementations`），NGCC 适配层位于 `src/ngcc/common`，级别由 `-DNGCC_PIKE_LEVEL=n` 加各级 `precomp/`+`gf/` 目录选择；`PIKE_XOF_BACKEND=2`（SM3）、`-lgmp`。仅构建压缩变体。审查文件：`src/ngcc/common/KEM_AlgorithmInstance.c`、`src/pike/ref/pikex_compressed/pike_compressed.c` 及其头文件、`src/precomp/ref/NGCC_*/include/encoded_sizes.h`、`src/hd/ref/hdx/*`。

一致之处：

- `pike_compressed.h:24-43` 的压缩传输格式精确重现实作大小，全部推导而非硬编码：`pk = 2·FP2 + TPLS + TWOPOW + 3·TMIN + 2 + 5·sizeof(int)`、`ct = 4·FP2 + 2·TWOPOW + 4·sizeof(int) + SS`、`sk_core = 3·SEC_TWOPOW + SEC_TORSION_D`。以 `FP_ENCODED_BYTES = 64/96/192`、`a = 162/260/514` 和规范 §5.1 的 C1/C2 位长求值，得到 389/592/1198（pk）、602/882/1746（ct）、83/142/299（sk_core），说明第 5 章参数*确实*被编译采用。
- `encrypt()`（`pike_compressed.c`）在结构上忠实实现规范 `DeriveCoins`：先 `pike_xof_stream_init(&state, seed, seed_len)`，随后用 `ibz_random_unit` 拒绝采样 `β1 ∈ (Z/C1Z)^×`、`β2 ∈ (Z/C2Z)^×`、`ω`、`t1, t2 ∈ (Z/DZ)^×`，其中 `t1t2 = t1·t2 mod D` 对应 `η_D ζ_D`。
- 随机性仅来自官方 DRNG：适配层将自己的 `randombytes()` 定义为 `get_random_number(&drng_algorithm, x, 8·xlen)`（`KEM_AlgorithmInstance.c:63-70`），构建明确将 `randombytes_system.c`（getrandom / /dev/urandom）移出链接。
- 重加密检查存在且条件方向正确（`KEM_AlgorithmInstance.c`，`kem_dec`）：解密 → `derive_gm` → `encrypt` → `compare_ct_for_kdf` → 相等时从 `m` 派生共享秘密，否则从 `dummy_m` 派生。

差异：

- **(a) 大小不匹配，规范与实现及提交自身 KAT 不一致。** 规范表 7.1（和表 1.1）给出压缩 `pk` = 405 / 595 / 1201、`sk` = 488 / 737 / 1500，而库和随附 `Test_Vectors/KAT_KEM_NGCC-*.txt` 均为 389 / 592 / 1198、472 / 734 / 1497。表 7.1 密文列正确。差异完全在公钥（NGCC-1 为 16 字节，NGCC-2、NGCC-3 为 3 字节），因此不是单一系统公式差异；两者 `sk = sk_core ‖ pk`，故 `sk` 列继承差异。
- **(a) KEM 私钥不含 `hpk` 或 `z`。** 规范算法 13 第 4 行为 `sk ← (sk0 ‖ pk ‖ hpk ‖ z)`。适配层定义 `PIKE_SK_BYTES = PIKE_SK_CORE_BYTES + PIKE_PK_BYTES`（`KEM_AlgorithmInstance.c:38`），`serialize_sk` 只写四个秘密标量与编码公钥。规范加入的两个分量均缺失。
- **(a) 公钥未绑定入 FO 哈希。** 规范算法 14 第 2–3 行计算 `hpk ← Hpk(pk)`、`(K̄, ρ) ← G(m ‖ hpk)`。实现的 `derive_gm` 为 `pike_xof(gm, SS, m, SS)`，即 `ρ = XOF(m)`，**完全没有 `hpk` 输入**，随后 `kem_enc` 调用 `encrypt(…, gm, …)`。共享秘密 `derive_ss_from_m_and_ct` = `XOF(m ‖ encode_ct(ct))`，因此也没有独立 `K̄`。§3.3.1 引入 `Hpk` 的公钥绑定/多目标对策缺失；`pk` 仅经密文间接进入 `ss`。
- **(a) 隐式拒绝秘密 `z` 被整个私钥哈希替代。** 规范算法 13 第 1 行采样 `z ← {0,1}^{2λ}`，算法 15 第 4/10 行返回 `KDF(z ‖ Hct(ct))`。`derive_dummy_m`（`KEM_AlgorithmInstance.c`）却对*完整*序列化私钥（秘密标量**及**嵌入公钥）与密文连接计算 `dummy_m = XOF(sk ‖ ct)`，拒绝密钥为 `XOF(dummy_m ‖ encode_ct(ct))`。这仍是以私钥为键的密文 PRF，未明显更弱，但不同于 IND-CCA2 证明（定理 8.2.3）所适用构造。
- **(a) 无域分离。** §3.1.2 要求 `H(KDF | ·)`，§3.3.1 定义四个不同函数 `Hpk`、`Hct`、`G`、`KDF`。实现对所用三个角色（`derive_gm`、`derive_dummy_m`、`derive_ss_from_m_and_ct`）调用单一无标签 `pike_xof(out, outlen, in, inlen)`，没有前缀或标签。角色仅因不同输入长度偶然分离（NGCC-1 为 32、32+602、472+602）。适配层任何位置都没有 `"KDF"` 字符串。
- **(a) `ω2` 抽取群比算法 10 规定小 4×。** 算法 10 第 1 行要求 `ω2 ← (Z/2^a Z)^×`，第 6–7 行使用 `ω2^{-1} mod 2^a`。`encrypt()` 计算 `A = TORSION_PLUS_2POWER >> 2 = 2^{a−2}`，随后 `ibz_random_unit(&omega, &A, &state)` / `ibz_invmod(&omega_inv, &omega,
  &A)`，即 `ω2 ∈ (Z/2^{a−2}Z)^×`。掩蔽熵比规定少两位。（可能规范此处应写 `2^{a−2}`，与确实使用 `(Z/2^{a−2}Z)^×` 的算法 9 第 2 行一致，但按现有文本两者不一致。）
- **(a) 规范异常/`try…catch` 约定未实现。** 规范算法 1 定义异常约定，算法 15 第 1–4 行以 `try/catch` 包裹 `PKE.Decrypt`，使解密错误返回隐式拒绝密钥。C 中无此机制：同源层在错误条件使用 `assert()`；`src/hd/ref/hdx/hd.c:123` 与 `src/hd/ref/hdx/theta_isogenies.c:59,84` 是错误分支中的无条件 `assert(0)`，同文件还有约 ~20 个结构 `assert()` 检查。测试框架终止落在其中两处（`review-o48.md`）：三个级别的 `kem-ciphertext-flip` 和全零密文触发 `src/ec/ref/ecx/biextension.c:185: point_ratio: Assertion 'is_point_equal(…)'`，`kem-wrong-secret-key` 触发 `src/hd/ref/hdx/theta_isogenies.c:1642: theta_chain_comput_strategy`（`assert(is_split)`）。NGCC 构建未定义 `NDEBUG`（见 `kem-31/Makefile`、`DEFS_`），因此畸形密文到达 `abort()` 而非捕获分支；这正是 `security_findings.md` 已记录的确认问题（各级全部固定长度变异与全零密文均终止）。候选自己的文档化构建使用 `CMAKE_BUILD_TYPE=Release`，即 `-DNDEBUG`，将断言*编译移除*；失败条件随后带无效 theta 结构继续，而非被捕获。因此两种构建都未实现算法 15 捕获分支。这是拒绝服务/健壮性缺陷，不是机密性攻破：测试框架从未观察到保留原共享秘密。
- **(c) 传输格式依赖 `sizeof(int)`。** `PIKE_COMPRESSED_PK_ENCODED_BYTES` 包含 `5 * sizeof(int)`，`PIKE_COMPRESSED_CT_ENCODED_BYTES` 包含 `4 * sizeof(int)`，`pk_encode` 对每个提示推进 `offset += sizeof(int)`。因此序列化密钥/密文长度依赖平台，而非由规范固定；规范完全没有给出这些“提示”整数的编码。
- **(c)** `PIKE_COMPRESSED_SHARED_SECRET_BYTES` 在 `pike_compressed.h:20` 默认 32，NGCC-3 仅通过 `src/ngcc/CMakeLists.txt:50` 的一行 `target_compile_definitions` 提高为 64。因此共享秘密长度是构建系统属性，而非参数组常量；`precomp/ref/NGCC_3` 没有编码它。

未验证（仅源码阅读，无执行，无构造输入）：KLPT / 理想到同源密钥生成、(2,2)-theta 链、算法 11 第 4 行 Tate 配对指数管理、第 4 章压缩/解压缩正确性、第 8/9 章安全与失败分析。未追踪 `pk_decode` / `ct_decode` 是否验证输入（曲线/点阶、标量范围）；已观察终止表明可能没有。
