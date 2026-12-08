# kem-25 NEV：算法概述

[English](pseudocode-en.md)

在 `R_q = Z_q[x]/(x^n+1)` 上的 NTRU/RLWE 混合 KEM。单向 PKE（`NEV-PKE-OW`）是 NTRU 风格方案 `h = g/f`，其中 `f = f' + v^{-1}`，`v = 1 − x^{n/k}`，`v^{-1} = ((q+1)/2)(1 + x^{n/k} + … + x^{(k−1)n/k})`。消息不是嵌入陪集，而是通过随机编码 `Pt2noise` 嵌入*噪声内部*，由相关/向量解码器 `Noise2Pt` 恢复，每消息位使用 k = 4 个系数，因此无需额外密文分量。IND-CCA KEM 是采用**显式拒绝**的 FO 变换。

规范：`kem-25-spec.pdf`（98 页），§3.1（Pt2noise/Noise2Pt，引理 3）、§3.2（NEV-PKE-OW）、§3.5（NEV-KEM-CCA）；实现级重述见 §5.7/§5.10（算法 15–18、25–27）；参数见表 2（第 18 页）。

## 参数

各组均为 k = 4（每消息位 4 个环系数），`κ = SEED_BYTES` = 消息 = 共享秘密长度，`n/k = 8κ` 位。`B_η` = 中心二项分布；`T_{1/p}` = 三元分布，各有 `Pr[±1] = 1/p`；`T*_{1/3}` = 其舍入变体。三个“-C*”（压缩）组将未压缩密文 `c = hr+m` 替换为 `c' = ⌊h^{-1}m · 256/769⌉`（注 5）。

| 参数组（目录） | PARAMS | n | q | κ | χ_f | χ_g | χ_r | χ_e | 压缩 | DFR | NTRU 原始攻击 经典/量子 | MATZOV† | 声称值 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NEV-C1*（NEV-C1-c） | 1 | 512 | 769 | 16 | B1 | B2 | T*_{1/3} | B2 | 是 | 2^−160 | 132/116 | 129 | 128 |
| NEV-R1（NEV-R1） | 4 | 512 | 1409 | 16 | B3 | B3 | B3 | B3 | 否 | 2^−133 | 135/119 | 134 | 128 |
| NEV-D1（NEV-D1） | 7 | 512 | 3329 | 16 | B7 | B7 | B7 | B7 | 否 | 2^−136 | 135/118 | 134 | 128 |
| NEV-C1（NEV-C1） | 10 | 512 | 769 | 16 | B1 | B2 | T_{1/3} | B2 | 否 | ≈2^−160 | ≈132/116 | ≈129 | 128 |
| NEV-C2*（NEV-C2-c） | 2 | 1024 | 769 | 32 | B1 | T_{1/8} | T*_{1/3} | B2 | 是 | 2^−162 | 266/234 | 268 | 256 |
| NEV-R2（NEV-R2） | 5 | 1024 | 1409 | 32 | B2 | B2 | B2 | B2 | 否 | 2^−158 | 284/250 | 261 | 256 |
| NEV-D2（NEV-D2） | 8 | 1024 | 3329 | 32 | B4 | B4 | B4 | B4 | 否 | 2^−217 | 280/246 | 264 | 256 |
| NEV-C2（NEV-C2） | 11 | 1024 | 769 | 32 | B1 | T_{1/8} | T_{1/3} | B2 | 否 | ≈2^−162 | ≈266/234 | ≈268 | 256 |
| NEV-C3*（NEV-C3-c） | 3 | 2048 | 769 | 64 | T_{1/8} | T_{1/8} | T*_{1/3} | B1 | 是 | 2^−163 | 546/480 | 521 | 512 |
| NEV-R3（NEV-R3） | 6 | 2048 | 1409 | 64 | T_{1/3} | T_{1/3} | T_{1/3} | B2 | 否 | 2^−147 | 583/513 | 526 | 512 |
| NEV-D3（NEV-D3） | 9 | 2048 | 3329 | 64 | B2 | B3 | B2 | B3 | 否 | 2^−301 | 572/503 | 516 | 512 |
| NEV-C3（NEV-C3） | 12 | 2048 | 769 | 64 | T_{1/8} | T_{1/8} | T_{1/3} | B1 | 否 | ≈2^−163 | ≈546/480 | ≈521 | 512 |

（规范表 2 列出九个 C*/R/D 组；§4 正文将三个未压缩“NEV-C1/2/3”组描述为仅将 `χ_r = T_{1/3}` 替代 `T*_{1/3}`，“其估计安全性与解密失败率基本相同”，因此使用 ≈ 项，规范未将其列入表格。）

大小（字节），规范表 2 与构建后的参考库（实测）对比。表 2 仅给出 (PK, CT)；私钥为 `(sk', pk, H1(pk))`，即 `2·POLY_BYTES + κ`，与库报告一致。

| 实例 | pk 规范值 | pk 实现值 | ct 规范值 | ct 实现值 | sk（推导值） | sk 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| NEV_512_769_C_ICCS | 615 | 615 | 512 | 512 | 1246 | 1246 | 16 | 是 |
| NEV_512_1409_ICCS | 672 | 672 | 672 | 672 | 1360 | 1360 | 16 | 是 |
| NEV_512_3329_ICCS | 768 | 768 | 768 | 768 | 1552 | 1552 | 16 | 是 |
| NEV_512_769_ICCS | 615 | 615 | 615 | 615 | 1246 | 1246 | 16 | 是 |
| NEV_1024_769_C_ICCS | 1229 | 1229 | 1024 | 1024 | 2490 | 2490 | 32 | 是 |
| NEV_1024_1409_ICCS | 1344 | 1344 | 1344 | 1344 | 2720 | 2720 | 32 | 是 |
| NEV_1024_3329_ICCS | 1536 | 1536 | 1536 | 1536 | 3104 | 3104 | 32 | 是 |
| NEV_1024_769_ICCS | 1229 | 1229 | 1229 | 1229 | 2490 | 2490 | 32 | 是 |
| NEV_2048_769_C_ICCS | 2458 | 2458 | 2048 | 2048 | 4980 | 4980 | 64 | 是 |
| NEV_2048_1409_ICCS | 2688 | 2688 | 2688 | 2688 | 5440 | 5440 | 64 | 是 |
| NEV_2048_3329_ICCS | 3072 | 3072 | 3072 | 3072 | 6208 | 6208 | 64 | 是 |
| NEV_2048_769_ICCS | 2458 | 2458 | 2458 | 2458 | 4980 | 4980 | 64 | 是 |

全部 12 个 KAT 均重现（通过 ×12）。

## 伪代码

一个块覆盖全部 12 组；组间仅 `(n, q, κ)`、四种分布及密文是否压缩不同。

### 明文编码 / 解码（规范 §3.1，图 4）
```
v = 1 - x^{n/k},   v^{-1} = ((q+1)/2) * (1 + x^{n/k} + ... + x^{(k-1)n/k}),  k = 4

Pt2noise(M, eta):                                  # M in {0,1}^{n/k}
  s_0..s_{2k*eta-2} <- $ ({0,1}^{n/k})^{2k*eta-1}
  s_{2k*eta-1} = M XOR (s_0 XOR ... XOR s_{2k*eta-2})     # M hidden in the parity
  lay (s_0..s_{2k*eta-1}) out as 2*eta rows x n columns; column i gives the
  2*eta B_eta coins for coefficient i:
      m_{i*n/k + j} = sum_{t<eta} ( s_{2*i*eta+t, j} - s_{2*i*eta+eta+t, j} )
  return m in R_q                                  # marginally distributed as B_eta

Noise2Pt(w):
  w~_i = (w_i - (q+1)/2) mod± q                 for all i in [n]
  t_j  = sum_{i = j mod n/k} |w~_i|             for all j in [n/k]   (k terms)
  M_j  = 1 if t_j < k*(q-1)/4 else 0
```

### NEV-PKE-OW（规范 §3.2 / 算法 15–18）
```
KeyGen():
  repeat  f' <- chi_f ;  f = f' + v^{-1}   until f invertible in R_q
  repeat  g  <- chi_g                       until g invertible in R_q
  return pk = h = g/f,  sk = f

Enc(pk = h, M ; rho):
  r <- chi_r  (coins from PRG(rho,0));  m <- Pt2noise(M, eta_e)  (coins PRG(rho,1))
  return c = h*r + m                       # compressed sets: c' = round( h^{-1}*m * 256/769 )

Dec(sk = f, c):
  w = f*c = g*r + f'*m + e' + v^{-1}*mbar
  return M' = Noise2Pt(w)
```

### NEV-KEM-CCA（规范 §3.5 / 算法 25–27）
```
KeyGen():  (pk,sk') <- PKE-OW.KeyGen();  sk = (sk', pk, H1(pk))

Encap(pk): M <- $ {0,1}^{n/k}
           (K, rho) = H2( M || H1(pk) )
           c = PKE-OW.Enc_internal(pk, M ; rho)
           return (c, K)

Decap(sk, c):
           M'        = PKE-OW.Dec(sk', c)
           (K', rho')= H2( M' || H1(pk) )
           c'        = PKE-OW.Enc_internal(pk, M' ; rho')
           if c' != c: return _|_        # EXPLICIT rejection (spec Alg. 27 line 6)
           return K'
```

对称角色（`api.h`）：`H1 = Hash`（κ 字节输出）、`H2 = Hash2`（2κ 字节输出），噪声 PRG 为 `KDF`。NGCC 构建（`-DUSE_ICCS`）中三者均为官方 ICCS `pseudoXOF`/`sm3hash`/`pseudohash`；候选自己的构建（`-DUSE_SHA3`）改用 SHAKE-128/256/512。

## 实现与规范的对照

构建目录：`Implementations/Reference_Implementation/NEV-*`，含 `poly.c ntt.c owpke.c verify.c sample.c pack.c cca.c cpa.c symmetrics/*
kat_test/{rng,drng,KEM_AlgorithmInstance}.c`，`-DPARAMS=<1..12> -DUSE_ICCS`。**全部十二个目录逐字节一致**（将 `cca.c owpke.c sample.c poly.c pack.c params.h` 与 NEV-R1 用 `diff` 核对），参数组完全由 `-DPARAMS=N` 选择，因此一次审查覆盖全部十二个。

一致之处：

- 规范表 2 的所有分布均由 `params.h` 的 `ETA_F/ETA_G/ETA_R/ETA_E` 重现，其中 1–7 选择 `poly_binomial_dist<η>`（B_η），两个哨兵值 8 → `poly_bias8_ternary`（T_{1/8}）、9 → `poly_bias3_ternary`（T_{1/3}）（`sample.c:843-912`）。全部 12 列已检查，例如 PARAMS=2 → `(ETA_F,ETA_G)=(1,8)` = `(B1, T_{1/8})` = 规范 NEV-C2*，PARAMS=6 → `(9,9,9,2)` = `(T_{1/3},T_{1/3},T_{1/3},B2)` = NEV-R3。`poly_bias8_ternary` 确实产生 `Pr[±1] = 1/8`（非零概率为 1/2 的 `cbd1` 样本与独立 1/2 掩码按位与）；`ternary3`（`sample.c:87-106`）是采用拒绝采样的 3 进制展开，即均匀三元分布 = T_{1/3}。
- 各组 `POLY_BYTES` 与规范表 2 的 PK 列完全相等，压缩组使用 `PKE_OW_CT_BYTES = PARAM_N`，即表中 CT 列。`KEM_CCA_SK_BYTES
  = PKE_OW_SK_BYTES + PK + κ` 与规范 `sk = (sk', pk, H1(pk))` 一致。
- `poly_add_vinv`（`poly.c`）在四个位置 `0, d/4, d/2, 3d/4` 加 `(q+1)/2`，即 k = 4 时的 `v^{-1} = ((q+1)/2)Σ x^{i n/k}`，与 §3.1 一致。
- 未压缩分支（`owpke.c:93-169`）的 `ow_pke_keypair` / `ow_pke_enc_interal` / `ow_pke_dec` 按 §3.2 精确实现 `h = g/f`、`c = h r + Pt2noise(M)`、`w = f c`、`M' = Noise2Pt(w)`。三个压缩组使用的 `COMPRESS == 1` 分支（`owpke.c:14-89`）遵循注 5：存储公钥为 `f/g`（规范的 `h^{-1}`），`sk = g`，不采样 `r`，`c = poly_compress(pk · Pt2noise(M))`，解密计算 `Noise2Pt(g · poly_decompress(c))`。可逆性拒绝循环每次重试增加 PRG nonce，因此不重复使用随机币。
- FO 包装层（`cca.c:12-52`）逐行符合算法 25–27，包括将 `H1(pk)` 存入 `sk` 并在解封装复用而非重算，以及由 `Hash2(M ‖ H1(pk))` 产生 `(K ‖ ρ)`。
- NGCC 构建的随机性仅来自官方 DRNG：`kat_test/rng.c` 将 `randombytes()` 定义为 `get_random_number(&drng_algorithm, x, 8*xlen)`，替换随附的 `randombytes.c`。`ow_pke_keypair` 还在使用种子前对其哈希。

差异：

- **(b) 代码继承了规范内部不一致：压缩组使用显式拒绝，但 §4 说需要隐式拒绝。** 规范 §4（第 18 页）指出 `c' = ⌊h^{-1}m·256/769⌉` 压缩“代价是引入基于舍入的困难性假设，**并要求安全证明采用隐式拒绝策略**”。但规范自己的算法 27（§5.10）返回 ⊥，`cca.c:47-51` 是全部十二组共用的唯一实现：`fail = verify(...); if (!fail) { ss = kr; } return fail;`。因此 NEV-C1*、NEV-C2*、NEV-C3*（构建为 `NEV_*_769_C_ICCS`）随附显式拒绝，与其声称的 IND-CCA 证明所适用的变换不同。`cca.c` 任何位置均无依赖 `COMPRESS` 的分支。
- **(c) 拒绝时 `kem_cca_dec` 不改共享秘密缓冲区**（`cca.c:48-51`），仅通过返回值报告。这忠于规范的 ⊥，但意味着忽略返回码的调用者读取 `ss` 先前内容而非伪随机值；`sk` 中完全没有隐式回退密钥。
- **(c) `Noise2Pt` 中两个相互抵消的差一错误。** 规范 §3.1 要求 `w̃_i = (w_i − (q+1)/2) mod± q`，`M_j = 1 iff t_j < k(q−1)/4`（k = 4 时等于 `q−1`）。代码（`pack.c` 的 `flipabs` 与 `poly_tomsg`）使用 `|caddq(w_i) − ⌊q/2⌋|`，即 `(q−1)/2`，比 `(q+1)/2` 小一；随后在 `t_j − q` 为负时判定 `M_j = 1`，即 `t_j < q`，而非 `t_j < q − 1`。因此判定边界可与规范相差最多 5 个单位。由于正确/错误间隔约为 `k(q+1)/2 − k(q−1)/4 ≈ 1400`，这远在噪声裕量内，不会可测地改变表中 DFR；但不是规定规则，且实现内部不一致（`poly_add_vinv` 使用 `(q+1)/2`，`flipabs` 使用 `⌊q/2⌋`）。
- **(c) ICCS 构建的域分离是偶然实现的。** SHA3 构建中 `H1`、`H2` 与噪声 `KDF` 是三种不同原语（SHAKE-128/256/512）。`-DUSE_ICCS` 下（`symmetrics/hashkdf.c:58-119`），`hash128`、`kdf128`、`kdf256`、`kdf512` 调用 `pseudoXOF`，`hash256` 调用 `sm3hash(256, …)`，`hash512`/`hash1024` 调用 `pseudohash(512/1024, …)`，**均无标签或前缀**；`poly_bias3_ternary` 使用的流式 `KDF_ABSORB`/`KDF_SQUEEZEBLOCK` 对每个 32 字节块执行 `sm3hash(256, input ‖ be32(counter))`（`hashkdf.c:17-54`）。共用函数的角色（例如 κ = 16 时 `H1` 与 `KDF` 均为 `pseudoXOF`）仅因输入长度恰好不同而保持分离（`H1` 吸收 `POLY_BYTES`，`H2` 吸收 `2κ`，`KDF` 吸收 `κ+1`，密钥生成种子哈希吸收 `κ`）。代码没有强制这一点，规范 §5.3“PRG 实例化”（表 3）描述的是 SHAKE 实例化，而非此实现。
- **(c) 未拒绝非规范解码。** `poly_frombytes`（`pack.c`）执行以 q 为基数的解码（`encode16`/`decode6` 将二/六个系数打包为 q 进制整数），没有范围检查；打包整数超过 `q^2`（另一种为 `q^6`）的密文解码出超范围系数。FO 重加密比较会拒绝此类密文，因此此处不可利用，但没有显式输入验证。
- **(c) 序列化说明。** 未压缩密文从*部分 NTT 域*写出（`owpke.c:142-147`：`poly_tobytes` 前未做逆 NTT），存储的 `sk = f` 也在 NTT 域。这是规范环元素的双射重编码，但规范 §5.5“R_q 元素编码”仅描述系数域的 q 进制打包，未说明打包元素处于哪个域，因此仅凭规范无法重建传输格式。

未验证：表 2 的 DFR、Core-SVP 与 MATZOV† 数值；部分 NTT 恒等式；以及 `poly_tomsg` 使用的精确系数索引置换（在 64 系数块内分组为 `{i, i+16, i+32, i+48}`，而非规范的 `i ≡ j mod n/k`）。两者在 NTT 顺序变换后相符，此处未重新推导，仅通过 KAT 重现确认其内部自洽。
