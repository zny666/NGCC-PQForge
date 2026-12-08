# sign-13 GreatWall：算法概要

[English](pseudocode-en.md)

VOLE-in-the-Head (VOLEitH) 签名：通过 Fiat–Shamir 编译得到的 NIZKPoK，证明知道公开值在 **Pylon** 下的原像。Pylon 是定义在 F_{2^n} 上的专用单向函数，采用逆梅森 S 盒、稠密线性化多项式线性层和嵌套前馈结构。安全性仅依赖 Pylon 的原像抗性以及 VOLEitH/QuickSilver 证明系统的可靠性（无结构化代数假设）；在 ROM/QROM 中满足 EUF-CMA。构造和代码源自 FAEST（faest-one-tree，单棵交错 GGM 树加搜索）。

规范：`sign-13-spec.pdf`（63 页，英文），§2.2（Pylon）、§2.3（方案）、算法 1–19。补充：`Algorithm specifications/Clarification4GreatWall.pdf`。`中文资料/` 目录仅包含已签署的行政/IP 表单，不含规范。

## 参数

Pylon（规范表 2）：每个变体对应一组参数，S 和 F 配置共用：

| 参数 | GW-128 | GW-192 | GW-256 | GW-512 | 含义 |
|---|---|---|---|---|---|
| λ | 128 | 192 | 256 | 512 | 安全参数 |
| n | 137 | 197 | 263 | 521 | 域次数，F_{2^n} |
| (e1,e2) | (70,75) | (94,105) | (129,136) | (248,273) | S 盒指数，S(x)=x^{(2^e−1)^{−1}} |
| f(X) | X^137+X^21+1 | X^197+X^21+X^2+X+1 | X^263+X^93+1 | X^521+X^32+1 | 不可约多项式 |
| r | 2 | 2 | 2 | 2 | Pylon 轮数（2 个 S 盒） |
| ℓ = 见证位数 | 288 | 400 | 528 | 1056 | w=(pt,x1)，各占 ⌈n/8⌉ 字节 |
| NGCC 等级（规范表 3） | 1 | 1 | 3 | 5 | 已由澄清文件替代：— / 1 / 2 / 3 |

VOLEitH 配置（规范表 10；k0,k1,τ0 由算法 18 按 n_ch = λ − w_grind 推导）：

| 实例 | τ | w_grind | T_open | k0 | k1 | τ0 | ℓ̂ = ℓ+2λ+B 位 |
|---|---|---|---|---|---|---|---|
| 128s | 11 | 7 | 100 | 11 | 11 | 0 | 560 |
| 128f | 16 | 8 | 108 | 8 | 7 | 8 | 560 |
| 192s | 16 | 8 | 183 | 12 | 11 | 8 | 800 |
| 192f | 24 | 8 | 184 | 8 | 7 | 16 | 800 |
| 256s | 22 | 6 | 246 | 12 | 11 | 8 | 1056 |
| 256f | 32 | 7 | 248 | 8 | 7 | 25 | 1056 |
| 512s | 44 | 0 | 512 | 12 | 11 | 28 | 2096 |
| 512f | 64 | 0 | 512 | 8 | 8 | 0 | 2096 |

B = 16（VOLE 一致性哈希为 λ+B 位）。PRG = AES-λ-CTR（§2.3.4）；λ = 512 时，代码不使用 AES，而是计算 SHAKE256(K ‖ (iv ⊕ ctr) ‖ 0x00)（`GreatWall512s/prgs.h:6-54`、`hash.h:95-130`），§2.3.4 未提及此情况。H0,H1,H2^j,H3 = SHAKE128（λ=128）/ SHAKE256（其他情况），使用 1 字节域分隔符（§2.3.4）。

大小（字节）。规范未给出闭式大小公式，仅列出表 10；“规范”列来自表 10（pk、sig）和算法 1（`sk := pt`，即 ⌈n/8⌉ 字节）。

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| 128s | 36 | 36 | 18 | 36 | 2758 | 2758 | pk/sig 一致，**sk 不一致** |
| 128f | 36 | 36 | 18 | 36 | 3396 | 3396 | pk/sig 一致，**sk 不一致** |
| 192s | 50 | 50 | 25 | 50 | 6804 | 6804 | pk/sig 一致，**sk 不一致** |
| 192f | 50 | 50 | 25 | 50 | 8012 | 8012 | pk/sig 一致，**sk 不一致** |
| 256s | 66 | 66 | 33 | 66 | 12236 | 12236 | pk/sig 一致，**sk 不一致** |
| 256f | 66 | 66 | 33 | 66 | 14260 | 14260 | pk/sig 一致，**sk 不一致** |
| 512s | 132 | 132 | 66 | 132 | 50012 | 50012 | pk/sig 一致，**sk 不一致** |
| 512f | 132 | 132 | 66 | 132 | 57812 | 57812 | pk/sig 一致，**sk 不一致** |

pk = ct‖iv_owf = 2·⌈n/8⌉（18,25,33,66 → 36,50,66,132），与表 10 完全一致。实现中的 sk = pt‖iv_owf 是规范 `sk := pt` 的两倍；详见下文。

## 伪代码

### KeyGen（规范算法 1，Pylon 见式 (2) / §2.2）

```
repeat
    pt  <-$ GF(2^n);  iv_owf <-$ {0,1}^n
    a1 := SHAKE(iv_owf||0);  a2 := SHAKE(iv_owf||1)
    (ct,x1,x2) := Pylon(iv_owf, pt), where           # Eq. (2)
        x1 = S1(M1(pt) + g1)                         # S_i(x) = x^{(2^{e_i}-1)^{-1} mod 2^n-1}
        x2 = S2(M2(x1+pt) + iv_owf)
        ct = M3(x2) + M2(x1+pt) + iv_owf + pt + g2
until <a1,x1> != 0 and <a2,x2> != 0                  # non-degeneracy for the dot constraints
return pk := (iv_owf, ct), sk := pt
```

### Sign（规范算法 2，结合算法 3–11）

```
 1 ctr := 0; rho <-$ {0,1}^lambda
 2 mu   := H1(ct || m ; 2*lambda)
 3 (r, iv_vole) := H3(pt || mu || rho)                       # r: lambda bits, iv_vole: 128 bits
 4 (com,decom,c_1..c_{tau-1},u,V) := VOLECommit(r, iv_vole, l+2*lambda+B)   # Alg.3: BAVC.Commit
 5                                                            #  (Alg.4, one interleaved GGM tree)
 6                                                            #  + ConvertToVOLE (Alg.5), c_i = u xor u_i
 7 chall1 := H2^1(mu||com||c_1..c_{tau-1}||iv_vole ; 5*lambda+64)
 8 u~ := VOLEHash(chall1,u); V~ := VOLEHash(chall1,V)         # Alg.6, universal hash to lambda+B bits
 9 hV := H1(V~)
10 (ct,x1,x2) := Pylon(iv_owf,pt);  w := (pt, x1)             # extended witness, l bits
11 d  := w xor u[0..l)
12 chall2 := H2^2(chall1 || u~ || hV || d ; 3*lambda+64)
13 u := u[0..l+lambda); V := V[0..l+lambda)
14 (a~, b~) := ZK.OWFProve(w,u,V,ct,iv_owf,chall2)            # Alg.7
15 ctr := -1
16 repeat                                                     # grinding, Alg.2 l.22-30
17     ctr := ctr+1
18     chall3 := H2^3(chall2 || a~ || b~ || ctr ; lambda)
19     if chall3[lambda-w_grind : lambda] != 0^{w_grind}: continue
20     I := DecodeAllChall3(chall3[0 : lambda-w_grind])        # Alg.19 / ChalDec Alg.18
21     decom_I := BAVC.Open(decom, I)                          # Alg.12, aborts if |S| > T_open
22 until decom_I != bot
23 return sigma := (c_1..c_{tau-1}, u~, d, a~, decom_I, chall3, iv_vole, ctr)
```

`ZK.OWFProve`（算法 7–11）：LinearTransform（算法 8）重新计算线路值 s1 = M1·pt⊕g1, y1 = x1, z1 = y1^{2^{e1}}, s2 = M2·(y1⊕pt)⊕iv_owf, y2 = M3^{-1}(ct⊕s2⊕g2⊕pt), z2 = y2^{2^{e2}}；两次 MulCstrnts（算法 9，s_j·y_j = z_j 模 f(X) 约减，即逆梅森关系）和两次 DotCstrnts（算法 10，<a_i^dot, x_i> ≠ 0）产生 (a0,a1)，再由 ZKHash（算法 11）压缩。

### Verify（规范算法 13，结合算法 14–15）

```
 1 parse sigma; (iv_owf,ct) <- pk; mu := H1(ct||m)
 2 if chall3[lambda-w_grind:lambda] != 0^{w_grind}: reject
 3 (com,Q') := VOLEReconstruct(decom_I, chall3[0:lambda-w_grind], c_1..c_{tau-1}, iv_vole)  # Alg.14
 4 if reconstruction failed: reject
 5 chall1 := H2^1(mu||com||c_1..c_{tau-1}||iv_vole ; 5*lambda+64)
 6 for i in [0..tau): (d_0..d_{k_b-1}) := ChalDec(chall3,i); D~_i := [d_j * u~]
 7                    Q_i := Q'_i xor [d_j * c_i]   (i>0)                 # undo the corrections
 8 Q~ := VOLEHash(chall1, Q);  hV := H1(Q~ xor [D~_0 .. D~_{tau-1}])
 9 chall2 := H2^2(chall1 || u~ || hV || d ; 3*lambda+64)
10 b~ := ZK.OWFVerify(d, Q[0..l+lambda), chall2, chall3, a~, ct, iv_owf)   # Alg.15
11 accept iff H2^3(chall2 || a~ || b~ || ctr ; lambda) == chall3
```

签名布局（由算法 2 第 32 行推导，规范未声明公式）：`(τ−1)·ℓ̂/8 + (λ+B)/8 + ℓ/8 + λ/8 + (2τ+T_open)·λ/8 + λ/8 + 16 + 4` 字节。该式精确复现全部八种实测大小（已进行数值核验）。

## 实现与规范对照

已检查（参考实现，`src/GreatWall*` → `Implementations/Reference_Implementation`）：`api.c`/`faest.c`（KeyGen/Sign/Verify 骨架、密钥打包）、`vole_commit.c`、`vector_com.c`（BAVC/GGM 与搜索）、`vole_check.c`、`quicksilver.c`、`owf_proof.c`（Pylon 关系）、`greatwall-<lvl>-matrix.c`（常量）、`faest.h`/`config.h`/`owf_proof.h`/`vole_params.h`（大小）。

一致项（抽查：每个实例 6 个常量 × 全部 8 个实例）：
- `config.h` 中的 `BITS_PER_WITNESS` / `ZERO_BITS_IN_CHALLENGE_3` / `BATCH_VECTOR_OPENING_SEEDS_TRESHOLD` 在**全部八个**实例中均等于规范表 10 的 (τ, w_grind, T_open)；这些值也编码在 `CRYPTO_ALGNAME` 中（例如 `sec128_gwccs_11_7_100`）。
- `faest.h:13-21` 的 `GREATWALL_SECRET_KEY_BITS` = 137/197/263/521 = 规范表 2 的 n。
- `greatwall.h` 的矩阵/常量符号准确包含表 2 的指数：`pow_mat_137_70/75`、`197_94/105`、`263_129/136`、`521_248/273`。
- `owf_proof.c:222-227` 使用 X^137 = X^21 + 1 约减，与规范表 2 中 n=137 时的 f(X) 一致。
- `owf_proof.c:531-662` 实现算法 8（M1、M2、M3^{-1}、Frobenius 幂），以及 2 次 MulCstrnts + 2 次 DotCstrnts，其中 α_i = SHAKE(iv_owf‖i)，与算法 7 第 7-12 行一致。
- `FAEST_SIGNATURE_BYTES`（`faest.h:35`）展开后对应上述布局，且全部八个实例均与实测大小一致；签名大小不存在偏差。

差异：
1. **(a) 私钥大小。** 规范算法 1 设置 `sk := pt`（⌈n/8⌉ = 18/25/33/66 字节）；实现保存 `pt‖iv_owf`（`faest.c:57-79`，`faest.h:26` 中的 `GREATWALL_SECRET_KEY_BYTES`）= 36/50/66/132 字节，恰好是规范值的 2×。对 NIST `crypto_sign(…, sk)` API 而言，功能上确实需要如此（签名需要 iv_owf，且无法通过其他方式恢复），但规范从未说明，表 10 也未给出 sk 大小。应修正规范文本。
2. **(b) μ 绑定整个公钥。** 规范算法 2 第 5 行 / 算法 13 第 3 行写作 μ = H1(ct‖m)；`faest.c:352` 对完整打包公钥 pk = ct‖iv_owf 求哈希。此差异无害（OWF 约束本就绑定 iv_owf），但属于记号/规范缺口。
3. **(b) 未记录的外层重启计数器。** `faest.c:369-379` 将 8 字节 `attempt_num` 与 sk‖μ‖ρ 一起输入 H3；规范算法 2 第 6 行只有 H3(pt‖μ‖ρ)。这是内部搜索耗尽 32 位计数器后触发的外层重新随机化循环（`faest.c:525-531`）；规范未描述该机制。
4. **(b) 规范内部 k0/k1 定义不一致。** §2.3（“小域实例化”）定义 k0 = ⌈λ/τ⌉, k1 = ⌊λ/τ⌋, τ0 = λ mod τ，但算法 18（ChalDec）使用 n_ch = λ − w_grind。算法 14 第 9 行（`pos != λ − w_grind`）和实现遵循算法 18；当 w_grind > 0 时，§2.3 的文本有误。
5. **(b) 安全等级表。** 规范表 3 映射为 128→L1, 192→L1, 256→L3, 512→L5；`Clarification4GreatWall.pdf` 改为 192→L1, 256→L2, 512→L3，并将 128 视为“附加变体”。两份文件不一致；澄清文件更新。

未验证（受时间限制）：未按 §2.2 要求从 SHAKE256("GreatWall-N") 重新生成 `greatwall-<lvl>-matrix.c` 中的轮常量/矩阵，也未重新检查 L 和 L^{-1} 的密度/置换拒绝条件。常数时间行为与 KAT 向量不在本文范围内（KAT：据 `security_findings.md`，8/8 通过）。
