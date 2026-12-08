# kem-32 QCTM (Quasi-Cyclic Twisted McEliece KEM)：算法概述

[English](pseudocode-en.md)

基于编码的 KEM，使用二元**扭曲 Goppa 码** `Γ(L, g, η)` 上的 **Niederreiter** 伴随式密文（声称 `η α_j^t / g(α_j)` 扭曲项可阻断 [19] 的 BIG QUAKE 结构性折叠攻击）。公开校验矩阵是*混合*系统矩阵 `H = [ I_{u−r0} T1 ; 0 T2 ]`，其中只有 `T1` 是 ℓ 块循环矩阵并被压缩；`T2` 是 `r0` 个普通“尾部”行。此 KEM 不采用重加密 FO：会话密钥直接为 `H(b, e, C)`，译码失败时令 `b = 0`、`e = s`（存储的随机向量），即带隐式拒绝的译码后哈希。

规范：`kem-32-spec.pdf`（25 页），§4（算法 1–7，单向函数）、§5（算法 8–11，KEM）、§6（安全性）、§8.2（大小）。

**未执行。** 此候选极慢（QCTM128 密钥生成 10 条记录约需 4 分钟，QCTM512 约需 45 分钟），所以下述审阅基于源码阅读，以及 RESULTS.md 中已记录的实测大小和 KAT 通过结果。

## 参数

`q = 2^m`，ℓ 为奇素数，满足 ℓ | q−1、ℓ | n，`t = ℓ t0`（t0 为奇数），`k = n − m(t−1) − 1`，错误重量 `w = (t−1)/2`，`u = m(t−1)+1`，`r0 = u mod ℓ`。`F_q = F_2[z]/f(z)`，`F_{q^{t0}} = F_q[y]/F(y)`。

| 参数 | QCTM128 | QCTM256 | QCTM512 | 含义 |
|---|---|---|---|---|
| m | 18 | 18 | 18 | `q = 2^18` |
| n | 10070 | 19000 | 38000 | 码长 |
| ℓ | 19 | 19 | 19 | 准循环块大小 |
| t0 | 15 | 27 | 53 | 奇数 |
| t = ℓ t0 | 285 | 513 | 1007 | Goppa 次数 |
| k | 4957 | 9783 | 19891 | 维数 |
| w = (t−1)/2 | 142 | 256 | 503 | 错误重量 |
| u = m(t−1)+1 | 5113 | 9217 | 18109 | 伴随式长度（位） |
| r0 = u mod ℓ | 2 | 2 | 2 | 尾部行 |
| f(z) | z^18+z^3+1 | z^18+z^7+1 | z^18+z^3+1 | F_q 模多项式 |
| F(y) | y^15+y^7+z^7 | y^27+z | y^53+y^6+z | F_{q^{t0}} 模多项式 |
| λ（哈希/密钥长度，位） | 256 | 256 | 512 | §3.1 |
| σ1 / σ2 | 18 / 36 | 18 / 36 | 18 / 36 | `≥ m` / `≥ 2m` |
| 最佳 ISD 攻击（最终） | 150.87 (MayOzerov) | 272.90 (MayOzerov) | 530.30 (BJMM) | 位，规范 §6.2 |
| 声明的 DFR | “无解封装失败”（§6.4） | 相同 | 相同 | 见下文 |
| 声称的安全性 | 128 | 256 | 512 | 比特 |

大小（字节）：规范给出了**两组互不一致**的数据：

| 实例 | 公钥 §3.2 | 公钥 §8.2 | pk 实现值 | 私钥 §3.3 公式 | 私钥 §8.2 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|---|
| QCTM128 | 167,919 | 167,987 | 167,987 | 23,299 | 192,545 | 192,545 | 640 | 640 | 32 | §8.2 是，§3.2/§3.3 **否** |
| QCTM256 | 595,541 | 595,662 | 595,662 | 43,905 | 641,942 | 641,942 | 1,153 | 1,153 | 32 | §8.2 是，§3.2/§3.3 **否** |
| QCTM512 | 2,374,489 | 2,374,727 | 2,374,727 | 87,766 | 2,467,243 | 2,467,243 | 2,264 | 2,264 | 64 | §8.2 是，§3.2/§3.3 **否** |

随附的 `Test_Vectors/KAT_KEM_QCTM128.txt` 包含 `PK_Len = 167987`、`SK_Len = 192545`、`CT_Len = 640`，与 §8.2 和库一致。

## 伪代码

### 密钥生成（规范算法 8–9，以及 1–4）
```
KeyGen():  delta <- $ {0,1}^lambda ;  return SeededKeyGen(delta)

SeededKeyGen(delta):
 1  E <- G(delta)                       # n + sigma2*(q-1) + sigma1*(t0+1) + lambda bits
 2  s      <- first n bits of E ;  delta' <- last lambda bits of E
 3  rho    <- next sigma1*(t0+1) bits
 4  (eta,g) <- GoppaPolynomial(rho) ;  if _|_ then delta <- delta'; restart
 8  rho_L  <- next sigma2*(q-1) bits
 9  L      <- DefinedSet(rho_L)        ; if _|_ then delta <- delta'; restart
14  (psi(T1), T2, Gamma') <- MatGen(Gamma = (g,L))  ; if _|_ then delta <- delta'; restart
18  pk <- (psi(T1), T2) ;  sk <- (delta, Gamma', s)

GoppaPolynomial(d):                                     # Algorithm 1
 2-4 beta_j <- first m bits of block j  (j < t0) ;  eta <- block t0
 5   if eta = 0 return _|_
 7   beta <- beta_0 + beta_1 y + ... + beta_{t0-1} y^{t0-1}  in F_q[y]/F(y)
 8   M <- minimal polynomial of beta over F_q
 9   if deg M != t0 return _|_
11   if v_l(ord(beta)) != v_l(q^{t0}-1) return _|_        # l-adic valuations must match
14   g(x) <- M( (x - 1/eta)^l )                           # monic irreducible, degree t = l*t0

MatGen(Gamma):                                            # Algorithm 4
     build the t x n twisted parity check over F_q, expand to the u x n binary Hhat_T,
     systematise: the first u-r0 rows must form [ I | T1 ] with T1 l-block-circulant,
     the remaining r0 rows are kept verbatim as T2;  return _|_ if that fails
```

### 封装（规范算法 5、6、10）
```
FixedWeight():                                            # Algorithm 5
 1  rho <- w * 2^j  where j is chosen so that q/2^j <= n < q/2^{j-1}
 2  repeat
 3     draw sigma1*rho uniform bits b
 5     d_j <- sum_{i<m} b[sigma1*j + i] * 2^i          for j < rho
 6     D <- ordered list of pairwise DISTINCT d_j lying in {0,..,n-1}
 7  until |D| >= w
 9  e <- indicator vector of the first w entries of D

Encaps(pk):
 1  e <- FixedWeight()
 2  C <- H e^T  in F_2^u                                  # Algorithm 6, Niederreiter
 3  K <- H(1, e, C)
```

### 解封装（规范算法 7、11）：译码步骤
```
Decode(C, Gamma' = (g, L', eta), pk):                     # Algorithm 7
 1  rebuild Hhat_T from Gamma'
 2  rebuild H from (psi(T1), T2)
 3  find Q^{-1} with Hhat_T = Q^{-1} H
 4  Hhat_T e^T = Q^{-1} C                                 # map the u-bit syndrome back
 5-7 lift to F_q coordinates -> the full t-coefficient syndrome  S = H^T e^T
 8  e <- TwistedGoppaDecode(S, g, L', eta)                # [36,37], NOT Patterson
 9  if e does not exist or wt(e) != w: return _|_

Decaps(C, sk = (delta, Gamma', s)):
 1  b <- 1
 2  e <- Decode(C, Gamma')
 3  if e = _|_ then e <- s ; b <- 0
 6  K <- H(b, e, C)
```
`TwistedGoppaDecode` 的实现：伴随式多项式 → 扩展欧几里得密钥方程求解，在次数 ≤ w 时停止（`twisted_euclidean`），得到 (σ = 定位多项式, τ = 求值多项式)；在 L 上进行 Chien 搜索寻找 σ 的根；对每个根，Forney 值 `τ(α_j)/σ'(α_j)` 必须为 1（二元码），否则拒绝；最后要求 `wt(e) == w`。

**声称的 DFR。** 规范 §6.4 声称“QCTM 无解封装失败”。这只是关于*接口*的陈述：`b = 0, e = s` 分支使解封装总有返回值。规范**没有给出概率界**，说明 `Decode` 对诚实生成的密文返回 ⊥ 的概率。隐含依据是 §4.7 的备注：“反复测试表明，本方案使用的扭曲 Goppa 码的最小距离为 t+1。此译码算法是最优的”，因此 `w = (t−1)/2 ≤ ⌊t/2⌋` 个错误总能纠正。最小距离这一主张来自实验断言，未经证明，却构成了全部正确性论证。

## 实现与规范的对照

构建目录：`Implementations/Reference_Implementation/QCTM{128,256,512}`，源码 `keccak.c kem.c m2e.c permutation.c gf.c poly.c goppa.c seeded_keygen.c
qctm<n>_kem_api.c decode.c roots.c rng.c KEM_AlgorithmInstance.c
.api-pkc-kat/drng.c`，`-DAPI_PKC_KAT_DRNG_BRIDGE -lcrypto -fcommon`。未链接：同目录随附的众多独立工具 `*_kat.c`、`*_speed.c`、`*_experiment.c`、`audit_*`、`verify_*`、`hybrid_roundtrip.c`、`recompute_*`。

### 如何用官方 DRNG 为 OpenSSL AES-CTR DRBG 播种

方案核心调用 `rng.c` 的 `randombytes()`，即标准 NIST-PQC AES-256-CTR-DRBG（`DRBG_ctx.Key`/`.V`、`AES256_CTR_DRBG_Update`），其中 `AES256_ECB` 通过 OpenSSL `EVP_EncryptUpdate` 实现，这也是需要 `-lcrypto` 的唯一原因。NGCC 适配器将它桥接到官方 DRNG：

```
init_local_rng_from_api_pkc_drng():                 # KEM_AlgorithmInstance.c:19-30
    unsigned char entropy_input[48];
    get_random_number(&drng_algorithm, entropy_input, 48*8);   # official DRNG
    randombytes_init(entropy_input, NULL, 256);                # seeds DRBG_ctx
    api_pkc_rng_ready = 1;

kem_keygen():  init_local_rng_from_api_pkc_drng()   # UNCONDITIONAL re-seed, every call
kem_enc():     ensure_local_rng_from_api_pkc_drng() # seeds ONLY if never seeded
kem_dec():     (no randomness needed)
```
`randombytes_init` 将 Key 和 V 清零，并对 48 字节种子材料执行一次 `AES256_CTR_DRBG_Update`（不传入个性化字符串），完全遵循 NIST KAT 构造。其结果是：

- 方案的所有随机性最终都来自 `drng_algorithm`，所以*间接*满足 NGCC“单个播种 DRNG”的要求。
- 官方 DRNG **每次密钥生成只提供 48 字节**。密钥种子 δ、支撑集排序、Goppa 多项式的随机量以及每个封装错误向量均来自 AES-CTR-DRBG 链，而非 `get_random_number`。
- 由于 `kem_enc` 使用 `ensure_` 而非 `init_`，从未调用 `kem_keygen` 而反复封装的调用方，会使用首次 `kem_enc` 时播种一次且之后不再播种的 DRBG。在 KAT 记录中，这正是向量可复现的原因；在应用中，则意味着每次封装调用*不会*从平台 DRNG 重新派生随机流。测试框架观察到的正是这一点：`review-o48.md` 记录 `kem-enc-drng-consumption (QCTM128): encapsulation did not advance the harness
  DRNG`，即首次密钥生成后，封装从 `drng_algorithm` 消耗零字节。
- 规范 §3.1 称 PRG `G`“可以由算法征集平台提供的 `get_random_number` 实例化”。实现没有这样做：`G` 是 AES-CTR-DRBG。

一致之处：

- `sizes.h` 从 `(m, n, ℓ, t)` 推导所有长度，并以 `_Static_assert` 固定 QCTM128 的 `PK = 167987`、`Γ' = 23299`、`s = 1259`、`API sk = 192545`、`CT = 640`、`SS = 32`、右侧宽度 4959、`psi(T1)` 行数 269、`T2` 行数 2；这些均符合规范 §3.3 的*公式*、§8.2 的表和库。从 §3.2 的参数手工推导会得到完全相同的数值。
- 会话密钥是截断为 `CRYPTO_BYTES` 的 `SHAKE256(b ‖ e ‖ C)`（`kem.c:388-410`），即规范的 `K = H(b, e, C)`，其中 `b` 字节在最前；`crypto_kem_dec`（`kem.c:657-684`）恰在译码失败时设置 `b = 0`，并从 `sk + SECRETKEY_S_OFFSET` 取得 `e = s`。分支方向正确，没有反转。
- 译码器（`decode.c:goppa_decode`）是真正的密钥方程译码器：扩展欧几里得算法在次数 ≤ w 时停止、Chien 搜索，以及 Forney 检查 `τ(α)/σ'(α) == 1` 和 `wt(e) == w`。“根过多”和“导数为零”路径均以拒绝结束。未发现 `min`/`max` 反转。
- `FixedWeight` 的 `ρ` 调度（`sizes.h:41-42`、`PARAM_RHO_MULT`）实现规范算法 5 第 1 行的减半规则；`PARAM_SIGMA1 = m`、`PARAM_SIGMA2 = 2m` 符合 `σ1 ≥ m`、`σ2 ≥ 2m` 的要求。

差异：

- **(b) 规范对公钥大小自相矛盾，且 §3.2 错误。** §3.2.1/§3.2.2/§3.2.3 给出 167,919 / 595,541 / 2,374,489 字节。将 §3.2 参数代入 §3.3 自身的公式 `pkbytes = ⌈((u−r0)/ℓ + r0)(n − u + r0)/8⌉` 得到 167,987 / 595,662 / 2,374,727，与 §8.2、库和随附 KAT 一致。§3.2 的数值少了 68 / 121 / 238 字节；其他位置类似表 1.1 的引用也沿用了它们。
- **(a/b) §3.3 的私钥公式只描述了私钥的一部分。** §3.3 给出 `skbytes = ⌈(n+t)m/8⌉` = 23,299 / 43,905 / 87,766，即仅 Goppa 数据 `Γ'`。实现的私钥是 `Γ' ‖ pk ‖ s`（`sizes.h`：`SECRETKEY_PK_OFFSET = SECRETKEY_GAMMA_BYTES`、`SECRETKEY_S_OFFSET = … + PUBLICKEY_BYTES`），大小为 192,545 / 641,942 / 2,467,243，与 §8.2 的正确报告一致；QCTM128 大了 8×。存储的公钥确实必需（算法 7 第 2 行将 `(ψ(T1), T2)` 作为 Decode 的输入），所以 §3.3 只是未写完整，但依据 §3.3 分配密钥存储的读者会出现八倍误差。
- **(a) 规范算法 9 第 18 行放入 `sk` 的种子 δ 没有存储。** 规范要求 `sk = (δ, Γ', s)`；序列化密钥为 `Γ' ‖ pk ‖ s`，不包含 δ。（密钥生成后没有算法使用 δ，因此功能不受影响，但格式不同于规范，也不同于 §3.3 公式暗示的格式。）
- **(a) `r0 = 2` 被硬编码。** `scheme_public_t_aligned()`（`kem.c:32-39`，三种实例均相同）在 `SYSTEMATIC_TAIL_ROWS == 2` 不成立时返回假；此时封装、解封装和密钥生成均以 `FAIL` 退出（`kem.c:414,461,563`）。规范通用地定义 `r0 = (m(t−1)+1) mod ℓ`，§7.2 将“r0 = u mod ℓ，T2 包含 r0 行”列为需*验证*的条件，而非固定常量。提交的三组参数恰好都给出 r0 = 2，因此目前看不出这一限制，但实现只支持这一个值。
- **(a) 随附参考代码中的调试跟踪保留秘密错误向量，并泄露译码失败原因。** `kem.c:18-21` 定义 `trace_dec_enabled()` = `getenv("LOCALLY_QUASI_CYCLIC_TWISTED_MCELIECE_TRACE_DEC") != NULL`。设置该环境变量后：`crypto_kem_enc` 将刚采样的错误向量复制到文件静态变量 `debug_last_error[ERROR_WEIGHT]`（`kem.c:640-644`）；`e` 完全决定会话密钥；解封装路径将译码器内部状态打印到 stderr（`kem.c:512-530`，`decode.c:goppa_decode` 打印 `syndrome_deg`、`locator degree out of range`、`zero derivative at j=…`、`forney check failed j=… value=…`、`decoded_weight=…`），即细粒度译码失败预言机。**每次**封装和解封装都会调用 `getenv`，且缓冲区无条件存在。默认未启用，但此类调试插桩不应出现在参考实现中。
- **(c) `FixedWeight` 采用拒绝而非去重。** 规范算法 5 第 6 行用范围内*两两不同*的抽样构造 `D`，循环直到 `|D| ≥ w`。`fixed_weight_from_bits`（`m2e.c`）取前 `w` 个范围内抽样，*允许*重复，然后扫描 `seen[]` 表；若有重复，则返回 `FAIL`，丢弃整块并重新抽样。二者均生成均匀的重量为 `w` 的支撑集，因此分布等价，但随机流消耗不同；严格按规范实现的独立版本无法复现这些 KAT。
- **(c) `H` 是 SHAKE-256，而非平台哈希。** §3.1 要求 2 称 H“可以由算法征集平台提供的 CryptHash 实例化”；代码使用随附 `keccak.c` 的 `FIPS202_SHAKE256`（因此构建未链接 `auxfunc.c`）。“可以”允许这种选择，但意味着 QCTM 唯一的对称原语不是国密标准算法。
- **(c) `crypto_kem_dec` 对译码成功与否并非常数时间**：它使用分支（`if (decrypt_nied(...) == SUCCESS)`）而非条件移动，且失败路径的工作量明显不同（`goppa_decode` 在第一个不合格根处中止）。`hash_session_key` 还会 `malloc` 一个长度公开的缓冲区，这本身没有问题，但秘密 `e` 被复制到堆内存中，`free` 前未清零。

未验证（未执行，且矩阵层规模很大）：`MatGen` 的系统化与 ℓ 块循环一致性检查、`GoppaPolynomial` 的 ℓ 进赋值测试、算法 7 第 1–7 步的 `Q^{-1}` 重构、§6.2 的 ISD 估算，以及“无解封装失败”主张所依赖的 §4.7 最小距离备注。
