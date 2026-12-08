# kex-09 TriQ-KEX 算法概述

[English](<pseudocode-en.md>)

TriQ-KEX 以基于编码的 TriQ-KEM 实例化 FSXY 通用变换（Fujioka–Suzuki–Xagawa–Yoneyama，PKC 2012）：这是**两条消息**的认证密钥交换，会话密钥为三个以交互记录为输入的带密钥 PRF 输出之异或，分别来自两个*静态* IND-CCA2 TriQ-KEM 封装（每个方向一个）和一个*临时* IND-CPA `TriQ-wKEM` 封装。声称目标是标准模型中的 CK+ 安全性。没有引入新的困难性假设：编码部分完全是配套 TriQ-KEM（即候选 **kem-37**）。

规范：`kex-09-spec.pdf`，15 页，英文（非中文）。协议见 §III（图 1 + §III-B…§III-G）；参数/长度见 §IV（表 1–3）。

## 轮数

规范各处均定义 **2 轮**（“两条消息”，§I、§III-A 图 1、§VI）。四个实例的 OBSERVED 均报告 `passes=2`，**一致**。`kex_generate_pass3_msg_a` 仅为返回 `-50` 的桩函数（`KEX_AlgorithmInstance.c:423-433`），对 2 轮协议而言正确。

## 编码机制（来自配套 TriQ-KEM 规范；见 `kem-37/pseudocode.md`）

KEX 规范**未重述**这些内容：§III-B/§IV 明确引用配套 TriQ-KEM 文档，因此以下全部从 kem-37 交叉引用，而非来自 `kex-09-spec.pdf`。

* 族：`R = F2[X]/(X^n − 1)` 上的 HQC 风格 **2-准循环**码，`n` 为本原素数。块结构：`pk = (seed(h), s = x + h·y)`，各块为 `n` 位；`ct = (u = r1 + h·r2, v = Encode(m) + Truncate(s·r2 + e), salt)`，其中 `u` 为 `n` 位，`v` 截断为 `n1·n2` 位，`salt` 为 32 字节。
* 重量：`x, y, r1, r2` 的 `wx = wy = wr`（67/132/196/260）；`e` 的 `we`（106/234/350/475）。与 HQC 不同，`wr < we`（不平衡）；`r1, r2` 还按**有界密度拒绝规则**采样：任何含 `L_bd` 个连续环位置的窗口中，支撑点不得超过 `γ` 个，最多重试 `N_max = 256` 次（`vector.c:244-256`）。
* 解码器：**级联 Reed–Solomon / 重复 Reed–Muller**，*不是*比特翻转。内码 `[n2, 8]` = RM(1,7) `[128,8,64]` 重复 `n2/128` 次，由快速 Hadamard 变换解码（`reed_muller.c`）；外码 `[n1, k/8, ·]_256` 为 RS，纠错能力 `δ = PARAM_DELTA` = 13/16/30/36，通过 Berlekamp–Massey + FFT 寻根解码（`reed_solomon.c`、`fft.c`）。组合见 `src/common/code.c:23-48`。
* DFR：kex-09 规范表 4 给出**自然 DFR** ≤ 2^-121.90 / 2^-173.35 / 2^-209.57 / 2^-230.00（这是 §III-H 的 KEX 正确性计算所用值），以及拒绝后 **CDFR** ≤ 2^-34.32 / 2^-85.63 / 2^-124.93 / 2^-146.56。会话级失败界为 2·DFR(static) + 1·DFR(ephemeral)。
* 从解码字得到共享秘密：`m' = C.Decode(v − Truncate(u·y))`，随后 `(K', θ') = G_KEM(H_KEM(ek) ‖ m' ‖ salt)`；KEM 共享秘密为 `K'`（`G` 输出的前 `κ/8` 字节），即解码字经过*哈希*，从不直接使用。KEX 会话密钥随后为 `SK = ⊕_{i∈{A,B,T}} G_FSXY,K'_i(ST)`。

## 参数

| 参数 | 128 | 256 | 384 | 512 | 含义 |
|---|---|---|---|---|---|
| κ | 128 | 256 | 384 | 512 | 经典安全性，位 |
| n | 16301 | 50363 | 97651 | 157627 | 准循环环长度（规范表 1） |
| n1 | 42 | 64 | 108 | 136 | F256 上的外层 RS 长度 |
| n2 | 384 | 768 | 896 | 1152 | 内层重复 RM 长度 |
| k | 128 | 256 | 384 | 512 | PKE 消息长度，位 |
| wx = wy = wr | 67 | 132 | 196 | 260 | 固定重量 |
| we | 106 | 234 | 350 | 475 | 错误重量 |
| \| seed\ | | 16 | 32 | 48 | 64 | 字节（RS_G = {0,1}^κ） |
| \| salt\ | | 32 | 32 | 32 | 32 | 字节，所有实例 |
| \|U_A\| = \|U_B\| | 4 | 4 | 4 | 4 | 字节（`"ID_A"` / `"ID_B"`，§VII-A） |
| 声称安全性 | 128 | 256 | 384 | 512 | 位；最低经典 ISD 146.7/277.0/404.1/532.1 |

长度（字节）：比较规范表 2–3 与已构建参考库（OBSERVED）：

| 实例 | 规范 pk | 实现 pk | 规范 sk | 实现 sk | 规范消息长度 | 实现消息 | 规范 ss | 实现 ss | 一致 |
|---|---|---|---|---|---|---|---|---|---|
| TriQ-KEX-128 | 2054 | 2054 | 2134 | 2134 | 6148+8180=14328 | 14328 | 16 | 16 | 是 |
| TriQ-KEX-256 | 6328 | 6328 | 6488 | 6488 | 18808+24952=43760 | 43760 | 32 | 32 | 是 |
| TriQ-KEX-384 | 12255 | 12255 | 12495 | 12495 | 36598+48678=85276 | 85276 | 48 | 48 | 是 |
| TriQ-KEX-512 | 19768 | 19768 | 20088 | 20088 | 59096+78648=137744 | 137744 | 64 | 64 | 是 |

**规范所有长度均与已构建库精确一致**，包括异常大的消息总长度（14 KB → 137 KB）。较大是因为 `M1` 携带完整 KEM 密文*及*完整临时公钥，`M2` 携带*两个* KEM 密文，这是 FSXY 使用 HQC 风格 KEM 的固有开销，并非编码错误：`|M1| = 8 + |c| + |ek|`、`|M2| = 8 + 2|c|`，其中 `|ek|/|c|` 来自表 2（2054/4086、6328/12472、12255/24335、19768/39320）。八项算术检查全部复现表 3。

规范**未列表给出状态长度**，但可由 §III-E/§III-F 推得：`sta = |CT_A|+|ek_T|+|dk_T|+|K_A|` = 8258/25256/49037/79112，`stb = 2|CT|+3|K|` = 8220/25040/48814/78832，二者均精确符合 OBSERVED。

## 伪代码（规范 §III；符号同图 1）

### Init_A / Init_B（§III-D，“参与方的静态密钥”）
```
Init_i():                                   # i in {A, B}; identical for both
  (ek_i^KEM, dk_i^KEM) <- TriQ.KEM.KeyGen()          # §III-B
        seed_KEM <-$ {0,1}^k ; (seed_PKE, sigma) <- XOF(seed_KEM)
        (ek^PKE, dk^PKE) <- TriQ.PKE.KeyGen(seed_PKE)
        ek^KEM = ek^PKE ;  dk^KEM = (ek^KEM, dk^PKE, sigma, seed_KEM)
  sigma_i  <-$ FS = {0,1}^kappa
  sigma_i' <-$ {0,1}^kappa
  pk_i^KEX := ek_i^KEM
  sk_i^KEX := (dk_i^KEM, sigma_i, sigma_i')
  state_i  := empty                                   # no state produced at Init
```

### pass1：GeneratePass1MsgA（§III-E）
```
Pass1_A(sk_A^KEX, pk_B^KEX):
  r_A <-$ {0,1}^kappa ; r_A' <-$ FS ; r_{T,A} <-$ RS_G = {0,1}^kappa
  rho_A <- F_{sigma_A}(r_A)  XOR  F'_{r_A'}(sigma_A')            # two PRFs
  (CT_A, K_A) <- TriQ.KEM.Encaps(ek_B^KEM ; rho_A)
  (ek_T^KEM, dk_T^KEM) <- TriQ.wKEM.KeyGen(r_{T,A})              # = KEM.KeyGen
  MESSAGE M1 := ( U_A , U_B , CT_A , ek_T^KEM )
  STATE  sta := ( CT_A , ek_T^KEM , dk_T^KEM , K_A )
```

### pass2：GeneratePass2MsgB（§III-F）
```
Pass2_B(sk_B^KEX, pk_A^KEX, M1 = (U_A, U_B, CT_A, ek_T^KEM)):
  K_A <- TriQ.KEM.Decaps(dk_B^KEM, CT_A)                         # FO, implicit rej.
  r_B <-$ {0,1}^kappa ; r_B' <-$ FS ; r_{T,B} <-$ RS_E
  rho_B <- F_{sigma_B}(r_B) XOR F'_{r_B'}(sigma_B')
  (CT_B, K_B) <- TriQ.KEM.Encaps(ek_A^KEM ; rho_B)
  (CT_T, K_T) <- TriQ.wKEM.Encaps(ek_T^KEM ; r_{T,B})            # = KEM.Encaps
  MESSAGE M2 := ( U_A , U_B , CT_B , CT_T )
  STATE  stb := ( CT_B , CT_T , K_A , K_B , K_T )
```
（无第 3 轮：协议在此结束）

### DeriveSS_A（§III-G）
```
Derive_A(sk_A^KEX, pk_B^KEX, M2, sta):
  K_B <- TriQ.KEM.Decaps(dk_A^KEM, CT_B)
  K_T <- TriQ.wKEM.Decaps_w(dk_T^KEM, CT_T)                      # §III-C
        m' <- PKE.Decrypt(dk^PKE, c_PKE); (K',theta') <- G_KEM(H(ek)||m'||salt)
        return K'          # NO re-encryption, NO comparison, NO implicit reject
  return FinalKey(...)
```

### DeriveSS_B（§III-G）
```
Derive_B(sk_B^KEX, pk_A^KEX, M1, stb):
  K_A, K_B, K_T already in stb; return FinalKey(...)

FinalKey():
  ST = ( U_A , U_B , ek_A^KEM , ek_B^KEM , CT_A , ek_T^KEM , CT_B , CT_T )
  K_A' = KDF(s, K_A) ;  K_B' = KDF(s, K_B) ;  K_T' = KDF(s, K_T)   # s = public salt
  SK   = G_FSXY,K_A'(ST) XOR G_FSXY,K_B'(ST) XOR G_FSXY,K_T'(ST)    # kappa bits
  erase local state
```

规范对 `F, F', G_FSXY, KDF` 未指定具体实例化，仅要求“对 API_PKC 辅助函数 `pseudoXOF` 作域分离调用”（§III-H、§VII-A）；确切标签及盐 `s` 的值**由实现定义**，因此该部分规范不完整，未尝试重建。

## 实现与规范对照

已检查（通过 `kex-09/Makefile` → `src/<label>` 符号链接）：全部 4 个实例的 `KEX_AlgorithmInstance.c`、`src/common/{kem.c, code.c}`、`src/ref/{triq_pke.c, vector.c, parsing.c}`，以及四个等级的 `src/ref/triq-N/parameters.h` 和 `src/common/triq-N/api.h`。`kex-09/review-o48.md` 不存在；`kex-09/security_findings.md` 记录 KAT PASS=4，未证实违反安全声明，全部协议级攻击为 `not_tested`，其中没有与下文矛盾之处。kem-37 在 KEM 层使用相同代码库。

**一致之处。**
* 参数抽查（6 个常数 × 4 个实例，均来自 `parameters.h`）：`PARAM_N` = 16301/50363/97651/157627、`PARAM_N1` = 42/64/108/136、`PARAM_N2` = 384/768/896/1152、`PARAM_OMEGA`（= wx,wy）和 `PARAM_OMEGA_R`（= wr）= 67/132/196/260、`PARAM_OMEGA_E`（= we）= 106/234/350/475、`SEED_BYTES` = 16/32/48/64、`SALT_BYTES` = 32。**全部 24 项符合规范表 1**（`k` 在 `PARAM_K` 中以字节表示：16/32/48/64 = k/8，一致）。
* `api.h` 的 `CRYPTO_{PUBLICKEY,SECRETKEY,CIPHERTEXT}BYTES` 在四个等级均精确复现规范表 2，`TRIQ_KEX_SK_BYTES = dk + 2·(κ/8)`、`M1/M2/STA/STB`（`KEX_AlgorithmInstance.c:30-38`）精确复现表 3 和 §III-E/F 的状态组成。
* `triq_fsxy_final_key`（`:271-279`）的交互记录顺序恰为 `ID_A, ID_B, pk_A, pk_B, CT_A, ek_T, CT_B, CT_T`，符合规范 ST。
* `Decaps_w`（`:214-240`）按 §III-C 要求正确省略重加密/比较/隐式拒绝；静态路径使用完整 FO `crypto_kem_dec` 和常数时间隐式拒绝（`kem.c:168-175`，`vect_compare` 返回 0/1，故 `result -= 1` 掩码正确）。
* 随机性使用规范：每个随机字节均来自官方 `get_random_number(&drng_algorithm, …)`（`:82-98`），也用来为内部 `prng_init` 提供种子。在已构建源码中检索 `rand()`、`srand`、`time(`、`getrandom`、`/dev/urandom`、`randombytes`，**均未发现**。
* `kex_generate_pass2_msg_b` 返回 `1`（`:420`），符合 `KEX_AlgorithmInstance.h:109`（“密钥交换完成时返回 1”）。

**差异/观察。**
1. **(a) 解码器失败返回不可达：任何位置都不检测 DFR。** `triq_pke_decrypt`（`src/ref/triq_pke.c:135-159`）无条件 `return 0`，从不报告解码失败。因此 `triq_wkem_dec`（`KEX_AlgorithmInstance.c:228-230`）的检查 `if (result != 0) return -1;` 是死代码，`kem.c:156` 的 `result` 对隐式拒绝掩码无贡献。解码失败仅表现为静默错误的 `K`，即 SK 不一致。考虑 2^-121…2^-230 的自然 DFR，这无实际危害，但代码自身错误路径不执行任何作用。
2. **(a) 有界密度拒绝没有失败路径。** `vect_sample_fixed_weight_bd`（`src/ref/vector.c:244-256`）最多循环 `N_max = 256` 次，若每个候选均被拒绝，仍**写入最后一个（已拒绝）支撑**，不报错。规范以有界密度为条件的 3-CW-QCSD 假设及 CDFR 值均假定条件成立。实际不可达（据 kem-37 约为 ≈2^-1175），因此属于规范对回退行为含糊，而非可利用错误。
3. **(a/b) 秘密随机性上的非常数时间拒绝循环。** 同一循环的迭代次数依赖采样的 `r1, r2`（由秘密 `θ` 派生），因此每次封装的运行时间泄漏秘密错误/随机支撑的密度。内部 `vect_check_bounded_density`（`vector.c:213-228`）也通过依赖秘密支撑值的三元表达式计算循环距离；仅最大值跟踪无分支。与 kem-37 相同，本处继承该发现。
4. **(b) 身份是硬编码常量，而非真实身份。** `triq_kex_id_a/b = "ID_A"/"ID_B"`（`KEX_AlgorithmInstance.c:62-63`）是固定 4 字节字面量，写入每条消息及每份交互记录；`triq_kex_has_id_pair` 仅检查这些字面量是否存在。规范允许为 KAT 如此处理（§VII-A），但这意味着 `U_A, U_B` 对 `ST` 贡献**零熵且没有身份绑定**；CK+ 声明的身份错绑/UKS 抵抗能力完全依赖 `ST` 中的 `ek_A^KEM, ek_B^KEM`。值得说明，因为规范 §III-G 写 `ST` 时仿佛 `U_A, U_B` 是真实参与方标识。
5. **(b) KDF 盐 `s` 是源码中按等级硬编码的字面量**（`KEX_AlgorithmInstance.c:249-252`，128/256/384/512 各有一个不同的 `SEED_BYTES` 长常量；已检查四者长度均正确完整）。规范称 `s`“包含在公共参数中”，却未给出值，因此此处规范不完整，无法据其验证常量。
6. **(c) 明文/随机币上未对齐的 `uint8_t*` → `uint64_t*` 转换**：`KEX_AlgorithmInstance.c:202` 的 `(const uint64_t *)coins` 和 `:228` 的 `(uint64_t *)m_prime`，与 `kem.c:107,156,164` 相同。在严格对齐平台上技术上属于 UB / 未对齐访问；在 x86-64 上可工作。这是可移植性问题，而非密码学偏离。
7. **(c) 解析接受非规范编码。** `triq_c_kem_from_string`（`src/ref/parsing.c:63-67`）和 `triq_ek_pke_from_string`（`:41`）直接 `memcpy` 原始 `⌈n/8⌉` 字节，不屏蔽未用高位（128 等级有 3 个闲置位）。静态 KEM 的重加密比较会拒绝这种密文；`Decaps_w` 没有比较，但 `ST` 逐字节绑定 `CT_T`，故修改 `CT_T` 导致 SK 不一致，而非成功协商。未发现攻击，但收到的 `CT_A`、`CT_B`、`CT_T` 或 `ek_T` 除长度检查外完全没有输入验证。

**未验证。** 表 4 的 DFR/CDFR 和 ISD 值（未重跑估计器）；FSXY 归约本身；`triq_fsxy_prf`/`triq_xof_label` 的 `pseudoXOF` 域分离是否确实产生独立的 `F`、`F'`、`G`、`KDF`（规范未固定实例化，无法对照）；重放/角色交换/反射行为，固定 `ID_A`/`ID_B` 标签使其成为自然攻击目标。
