# sign-22 Rhyme：算法概要

[English](pseudocode-en.md)

HAETAE / G+G 路线中的双峰 Fiat-Shamir 格签名（`As = qj mod 2q`，挑战 `c ∈ {0,1}^n` 的重量为 τ，无提示）。特点是 **3C 采样**：使用*短幺模*基将掩码向量尾部生成为 `y_bottom = 2·B_sig·X' +
e_bottom`，因此仅需 `σ ≥ η_ε(Z^{nd})` 即可实现统计隐藏。安全性依赖 **GA-MLWE**（MLWE 加幺模基的部分 Gram 矩阵，即 module-LIP 的弱化），在 (Q)ROM 中归约至 MSIS/MLWE 和 BimodalSelfTargetMSIS。签名使用 rANS 熵编码。

规范：提交的规范/基本信息 PDF **互换了**（已知，RESULTS.md）。71 页算法规范是 `Basic information.pdf`；`Algorithm specifications.pdf` 是 3 页基本信息表。下文引用均指向 `Basic information.pdf`：§3.3.2–3.3.4（构造 1–3）、§3.4（算法 5–7）、§4.1（身份识别协议）、§5.1 表 3（参数）。

## 参数

规范 §5.1 表 3。同一等级的 SHAKE 和 SM3 实例共用全部参数（`Makefile`：同一源码，`-DRHYME_MODE=<n>`，仅 XOF 后端不同），因此每个等级一列即可覆盖两者。

| 参数 | 128 | 256 | 384 | 512 | 含义 |
|---|---|---|---|---|---|
| n | 256 | 512 | 512 | 1024 | 环次数，R = Z[x]/(x^n+1) |
| q | 3329 | 9473 | 11777 | 18433 | 奇数模数（算术模 2q） |
| (k, l) | (2,3) | (2,3) | (3,4) | (2,3) | 模维度；d = k+l-1 |
| D | 10 | 10 | 14 | 10 | 扩宽的幺模维度（D > 4k+1） |
| τ | 30 | 58 | 113 | 115 | 挑战汉明重量 |
| η | 2 | 4 | 5 | 6 | 短行的 CBD 宽度 |
| σ_y | 122.0 | 180.0 | 182.0 | 266.0 | y1 的标准差 |
| B1 (‖z1‖∞) | 388 | 598 | 605 | 916 | 界，代码名 `RHYME_B0` |
| B2 (‖z_bottom‖∞) | 581 | 1219 | 1654 | 2209 | 界，代码名 `RHYME_B1` |
| B_L2 (‖z‖2) | 4685.06 | 12842.68 | 20258.77 | 31350.08 | 界 |
| 重复次数 | 2.73 | 2.99 | 2.95 | 2.69 | 预期签名迭代次数 |
| 声称的安全性 | 128 | 256 | 384 | 512 | 位，经典（伪造 130.25 / 257.99 / 384.94 / 518.97） |

大小（字节）。规范列 = 表 3 的“公钥/私钥/签名大小”行。实现列 = `OBSERVED/sign-22.txt`（各等级 `-SHAKE-` 和 `-SM3-` 实例相同）。

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Rhyme-{SHAKE,SM3}-128 | 800 | 800 | 11072 | 11072 | 1483 | 5156 | pk/sk 一致；sig 见下文 |
| Rhyme-{SHAKE,SM3}-256 | 1824 | 1824 | 22336 | 22336 | 3258 | 10308 | " |
| Rhyme-{SHAKE,SM3}-384 | 2720 | 2720 | 45760 | 45760 | 4743 | 14436 | " |
| Rhyme-{SHAKE,SM3}-512 | 3872 | 3872 | 44864 | 44864 | 7002 | 20612 | " |

## 伪代码

### KeyGen（规范算法 5，§3.4）
```
seed <- {0,1}^ρ0 ;  (seed_A, seed_sk, K) <- H_gen(seed)
A_gen <- expandA(seed_A) ∈ R_q^{k×(l-1)}
(B_ext, s'_tail) <- GenUnimod(1^λ, D)             # D×D unimodular over Z, first column s'_tail
(s_gen, e_gen, v) <- s'_tail                      # s_gen∈R_q^{l-1}, e_gen∈R_q^k, v∈R_q^{D-(k+l-1)} discarded
b_gen <- A_gen·s_gen + e_gen  mod q  ∈ R_q^k
A     <- (-2 b_gen + q j | 2 A_gen | 2 I_k) mod 2q ∈ R_2q^{k×(k+l)}
s     <- (1, s_gen, e_gen) = (1, s_tail)          # so that A·s = q j mod 2q
B_sig <- B_ext[1:k+l-1, 2:D] ∈ R_2q^{(k+l-1)×(D-1)}   # drop col 1 and the trailing D-d rows
return sk = (s, B_sig, K),  pk = (seed_A, b_gen)
```

### Sign（规范算法 6，§3.4）
```
A_gen <- expandA(seed_A);  A <- (-2b_gen + qj | 2A_gen | 2I_k) mod 2q
µ <- H_gen(seed_A, b_gen, M)
rnd <- 0^ρ0        # zeroes = deterministic mode; from RBG = randomized mode
seed_sig <- H_gen(K, µ, rnd);  count <- 0;  (z1, 2x) <- ⊥
while (z1, 2x) = ⊥:
    (rt1, rt2, rt3) <- expand(seed_sig, count)
    y1       <- Sample_Y1(rt1) ∈ Z^n                     # truncated to B1+R
    X'       <- Sample_Gaussian(σ,  rt2) ∈ R_2q^{D-1}
    e_bottom <- Sample_Gaussian(2σ, rt3) ∈ R_2q^{k+l-1}
    y_bottom <- 2·B_sig·X' + e_bottom ∈ R_2q^{k+l-1}
    w  <- A·(y1, y_bottom)^T mod 2q
    c  <- SampleInBall(w, µ) ∈ R_2                       # weight-τ binary challenge
    (z1, 2x) <- Sample_Z(c, y1, rt2)                     # Alg. 3, lightweight rejection
    if failed: count++ ; continue
    2X0      <- 2x + c ∈ R_2q                            # fix parity
    z_bottom <- y_bottom + 2·s_tail·X0 ∈ R_2q^{k+l-1}
    z        <- (z1, z_bottom)
    if ‖z1‖∞ > B1 or ‖z_bottom‖∞ > B2 or ‖z‖2 > B_L2:  count++ ; (z1,2x) <- ⊥
z_comp <- rANSEncode(z)
return σ = (z_comp, c)
```

### Verify（规范算法 7，§3.4）
```
z <- rANSDecode(z')
A_gen <- expandA(seed_A);  A <- (-2b_gen + qj | 2A_gen | 2I_k) mod 2q
w' <- A·z - q·c·j  mod 2q
µ  <- H_gen(seed_A, b_gen, M)
return 1 iff  c = SampleInBall(w', µ)
          and ‖z1‖∞ ≤ B1 and ‖z_bottom‖∞ ≤ B2 and ‖z‖2 ≤ B_L2
```
哈希/XOF 实例化（规范 §3.4 最后一段）：“我们对哈希函数和可扩展输出函数使用 **SHAKE256/SM3**”，对应 `H_gen`、`expandA` 和 `expand`。未给出更多填充或域分隔细节。

## 实现与规范对照

已检查内容。`sign-22/Makefile`（8 个实例 = 4 个等级 × 2 个 XOF 后端）。对应关系：`src/sign.c` → 算法 5/6/7（`crypto_sign_keypair` / `_signature` / `_verify`），`src/keygen/kg_main.c` + `kg_solver.c` → `GenUnimod`，`src/sampler.c` → `Sample_Y1`/`Sample_Gaussian`/`Sample_Z`，`src/encoding.c` + `rans_*.h` → rANSEncode/Decode，`src/packing.c` → pk/sk/sig 序列化，`src/fips202.c`（SHAKE）与 `sm3.c` + `sm3_xof.c` + `rhyme_xof.c`（SM3）→ XOF 层。

一致项。抽查 `Rhyme-SHAKE-128` 和 `-384` 的 `include/params_tables.h` 并与表 3 对照：`RHYME_N` 256/512、`RHYME_Q` 3329/11777、`(K,L)` (2,3)/(3,4)、`RHYME_DMAT`（= D）10/14、`RHYME_ETA` 2/5、`RHYME_TAU` 30/113、`RHYME_SIGMAY` 122/182、`RHYME_B0` 388/605、`RHYME_B1` 581/1654，全部一致。`RHYME_L2SQ` 21949787 = floor(4685.06²)，410418166 ≈ 20258.77²，与 B_L2 一致。`CRYPTO_PUBLICKEYBYTES = SEEDBYTES + K·POLYQ_PACKEDBYTES` 和 `CRYPTO_SECRETKEYBYTES = pk + d·D·n·8/8 + SEEDBYTES` 精确复现规范表的全部八个值。验证在挑战比较前执行规范全部三个界检查（`src/sign.c:495,499,502`），无遗漏。SM3 后端是规范认可的替代：`Rhyme-SM3-*/rhyme_xof.c` 将 `rhyme_shake256_*` 名称重定向至基于 ICCS `pseudoXOF()` 的 `sm3_xof256_*`，`src/sign.c` 仅使用 `rhyme_*` 名称。

**(c) 等价优化：“sig 实现”列是缓冲区上限，并非签名大小。** `CRYPTO_BYTES = 2 + CTILDEBYTES + 2 + (1+d)·N·4`（`include/params.h:99`，注释为“CRYPTO_BYTES 是填充上限”）为每个系数预留 4 字节，即 rANS 压缩前的最坏情况；传输格式为 `[u16 total_len][c̃][u16][rANS z-block]`。提交的 KAT 对 Rhyme-SHAKE-128 报告 `Sn_Len = 1480 / 1491 / 1481 …`，即接近规范的
1483。因此规范与代码的实际签名一致；仅 `sig_get_sn_len_bytes()` 报告上限。带宽对比应注意：5156 与 1483 的声明大小相差 3.5×。

**(b) 规范内部不一致：私钥公式与私钥表。** §5.1 给出 `|sk| = (k+l-1)·D·n·⌈log2(2η+1)⌉/8 + n/8`，128 等级下得到 4·10·256·3/8 + 32 = 3872 字节，而非其表 3 的 11072。实现按每系数 8 位存储短分组（`params.h:86 SK_SMALL_BITS 8`），并前置公钥，得到 800 + 4·10·256 + 32 = 11072，与表格及实测一致。公式的 ⌈log2(2η+1)⌉ = 3 位打包并非实际实现；表格列正确。

**(b) 规范与代码的命名/索引漂移。** 规范的 `B1`（`‖z1‖∞` 的界）在代码中是 `RHYME_B0`，规范的 `B2` 是 `RHYME_B1`；数值一致，但逐符号对比会误导读者。同样，代码 `params.h:25-55` 头部注释称实现为“**构造 4**（压缩幺模，`cut-F`）”，规范 §3.3.4 则为“构造 3（扩展幺模矩阵）”，§3.4 说明算法实例化构造 3 的实用变体。所述机制相同：仅保留 D×D 幺模基中 d = k+l-1 个短行，从不组装长行 F，并依赖 `D > 4k+1` 消除代数区分器（规范 §4“参数约束”）；因此差异在命名而非设计。

**(c) Verify 比较挑战*哈希*而非挑战。** 规范算法 7 第 6 行检查 `c = SampleInBall(w', µ)`；`src/sign.c:513-527` 则重新计算 `c̃' = XOF(pack(w') ‖ µ)`，与传输的 `c̃` 比较（`CTILDEBYTES = RHYME_MODE/4`），并通过 `SampleChallenge` 从 `c̃` 扩展 `c`。这是标准 Dilithium 风格的等价方法，可塑性严格更低，但规范将签名写作 `σ = (z_comp, c)`，传输格式却携带 `c̃`。

未验证。`GenUnimod`（规范 §3.3.3-3.3.4）仅阅读 `kg_main.c` 头部注释和互素后端开关（`USE_DP1_CHECK` / `USE_FULL_MNTRU_SOLVER` / `kg_solve_coprime_descent`）；规范没有对应算法框，因此无法对照规范文本检查重采样和互素条件。未逐行验证 rANS 频率表（`rans_freqs.h`）及 `Sample_Z`（规范算法 3、附录 A）。未构建或运行任何实例。
