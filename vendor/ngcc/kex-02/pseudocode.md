# kex-02 AFS-KEX：算法概要

[English](<pseudocode-en.md>)

完全由 KEM 构建、无需签名的四轮**双向认证**密钥交换（提交的变体为 **pMAKE-BW**）。每方的会话公钥是*组合*密钥 `cpk_U = pk_U + pk_U^e`：经认证的长期 MLWE 公钥与由种子新生成的临时公钥之和。双方分别向对方的组合密钥封装；两个 KEM 秘密经 PRF 生成会话密钥及两个*种子保护*密钥，后者通过 XOR 掩蔽各方的临时种子。对方再由恢复的种子重新生成 pk^e，从 cpk 中减去它以恢复长期密钥，并检查身份绑定。因此，认证过程中无需传输签名，完整协议也无需明文传输长期密钥。KEM 为 **BW-KEM**：MLWE PKE 的消息由嵌套 **Barnes–Wall 格码**承载（等级 1 使用 E8/BW8，更高等级使用 BW32），再按 [DHK+21] 风格施加带隐式拒绝的 FO 变换。

规范：`kex-02-spec.pdf`（104 页）。§2.1 BW-PKE/BW-KEM（图 1–2）、§2.2 pMAKE-BW（图 3）、§2.3 pUAKE-BW（图 4，未实现）、注 2.1（公钥标识符）、§2.6 表 1–2（参数）、§4 表 6（实现长度）。英文。

## 参数

| 参数 | AFS_KEX_C128 | AFS_KEX_C256 | AFS_KEX_C512 | 含义 |
|---|---|---|---|---|
| 编码格 | BW8 (E8) | BW32 | BW32 | 表 2 |
| (n, τ, µ0) | (8, 2, 4) | (32, 2, 32) | (32, 2, 32) | 编解码块、缩放、每块位数 |
| N | 256 | 256 | 512 | 环次数，R_q = Z_q[x]/(x^N+1) |
| q | 3329 | 3329 | 3329 | 模数（q̂ = 4096 为解码模数） |
| k | 2 | 4 | 4 | 模秩 |
| λ | 128 | 256 | 512 | 种子/KEM 密钥位数 |
| (η_s, η_e, η_ct) | (6, 6, 5) | (3, 3, 3) | (2, 2, 2) | CBD 宽度 |
| d_u | 10 | 10 | 10 | u 压缩位数 |
| d_v | 4 | 5 | 6 | v 压缩位数 |
| (sec.c, sec.q) | (131, 119) | (267, 242) | (556, 504) | 表 1 |
| δ / δ_AFS | 2^-138.14 / 2^-67.98 | 2^-209.94 / 2^-122.24 | 2^-232.71 / 2^-124.13 | 表 1 |
| \|M\| = (N/n)·µ0 | 128 bits | 256 bits | 512 bits | 消息空间 |

仅随附三组**基础** BW-KEM 参数。表 1 还列出 AFS-KEM-BW-C384 和四组“增强”参数（更大的 d_u、d_v），表 3 列出另一整套 AFS-KEM-ML 系列；这些均未实现。

长度（字节）：规范与构建出的参考库对比。相关规范表为 **表 6**（§4），报告的是*本 NGCC 接口实现*的长度；表 1 报告底层 BW-KEM 的 |pk| 和 |ct|，表 4 的 A 部分报告图 3 中 pMAKE-BW 的*协议*通信开销。

| 实例 | 表 6 的 pk | 实现 pk | 表 6 的 sk | 实现 sk | st_A | st_B | 表 6 的消息总长 | 实现消息总长 | ss | 轮数 |
|---|---|---|---|---|---|---|---|---|---|---|
| AFS_KEX_C128 | 1568 | 1568 | 3170 | 3170 | 64 | 64 | 1568 | 1568 | 16 / 16 | 4 / 4 |
| AFS_KEX_C256 | 3136 | 3136 | 6338 | 6338 | 128 | 128 | 2944 | 2944 | 32 / 32 | 4 / 4 |
| AFS_KEX_C512 | 6272 | 6272 | 12674 | 12674 | 256 | 256 | 6016 | 6016 | 64 / 64 | 4 / 4 |

所有数值均符合表 6，各轮拆分也一致（C128：第 1 轮 768、第 2 轮 784、第 3 轮 16、第 4 轮 **0**）。注意其结构：ICCS 的“长期公钥”为 **2 × |pk_BW-KEM|**，包含 `cpk_U ‖ pk_U`；ICCS 的“长期私钥”为 **2 × |sk_BW-KEM|**，包含 `csk_U ‖ sk_U`；st = 4·λ/8 保存 `seed_U ‖ K_SESSION ‖ K_ENC^B ‖ K_ENC^A`。底层 BW-KEM 长度（表 1）为 |pk|/|ct| = 784/768、1568/1440、3136/2944，均一致；BW-KEM |sk| = |sk_cpa| + |pk| +
| ID(pk) | + λ/8 = 1585 / 3169 / 6337.

**表 4 的 A 部分给出 pMAKE-BW 通信量为 3136 / 6080 / 12288 字节**，即 2·|pk| + 2·|ct| + 2·λ/8，是库传输量的两倍，因为图 3 中 cpk_A 和 cpk_B 是*消息*（第 1、2 轮），而 NGCC 映射将其纳入长期公钥。§4 明确说明了这一点。参见差异 1。

## 伪代码

### BW-PKE（图 1）
```
KeyGen():  ρ, σ ←$ {0,1}^λ;  A := SampleA(ρ);  (s,e) := SampleSE_{η1}(σ)
           t := As + e;      pk := (t, ρ);  sk := s

Enc(pk = (t,ρ), m; r):
    A := SampleA(ρ);  r := SampleR_{η1}(r);  (e1,e2) := SampleE_{η2}(r)
    u0 := A^T r + e1;        v0 := t^T r + e2
    u  := Compress_{q,2^du}(u0)
    v  := Compress_{q,2^dv}(v0 + ⌊PolyEncode(m)⌉)        # Barnes-Wall lattice code
    return c := (u, v)

Dec(sk = s, c = (u,v)):
    u' := Decompress(u, du);  v' := Decompress(v, dv)
    w  := ⌈(q̂/q)(v' − s^T u')⌋                            # lift to the decoding modulus q̂
    return PolyDecode(w mod± q̂)
```
`PolyEncode` 将 m 分为 N/n 个 µ0 位块，通过 `Encode_{C_{n,τ}(q/2^τ)}` 将各块映射到复 Barnes–Wall 格 C^{n/2}，再以步长 d 将实部/虚部交错放回多项式。`PolyDecode` 去交错后运行有界距离解码器 `Decode_{C_{n,τ}(q̂/2^τ)}`。

### BW-KEM（图 2）
```
KeyGen():   (pk,sk) ← BW-PKE.KeyGen();  z ←$ {0,1}^λ;  return (pk, (sk,z))
EKeyGen(pk = (t,ρ), seed):                                # deterministic, AFS-specific
    A := SampleA(ρ)                                       # reuse the PEER'S matrix seed
    (s_e, e_e) := SampleSE_{η1}(seed);   t_e := A s_e + e_e
    return (pk_e := (t_e, ρ), sk_e := s_e)
Encaps(pk):  m ←$ M;  (K, r) := H(ID(pk), m);  c ← BW-PKE.Enc(pk, m; r);  return (c, K)
Decaps((sk,z), c):
    m' := BW-PKE.Dec(sk, c);  (K', r') := H(ID(pk), m');  K̃ := H1(ID(pk), z, c)
    return  (m' = ⊥ or BW-PKE.Enc(pk, m'; r') ≠ c) ? K̃ : K'
```
`ID(pk)` 是“确定性公钥标识符”（注 2.1），仅用于随机预言机的域分离；规范未固定其定义，只要求 ID(cpk) 满足最小熵假设（定理 6.9）。

### pMAKE-BW：轮次结构（图 3）

规范定义 **4 轮**；OBSERVED 报告 `passes=4`。轮数一致，消息*内容*有差异，参见差异 1。

规范（图 3）：
```
Init_A / Init_B:  (pk_U, sk_U) ← BW-KEM.KeyGen(); CA binds id_U to pk_U;  st_U = ε

pass 1  A → B:  seed_A ←$ {0,1}^λ
                (pk_e^A, sk_e^A) ← EKeyGen(pk_A, seed_A)
                t_c^A := t_A + t_e^A;  cpk_A := (t_c^A, ρ_A);  csk_A := (s_A + s_e^A, z_A)
                m1 = cpk_A ;   st_A = (seed_A, csk_A)
pass 2  B → A:  same composite construction for B, then
                (ct_A, K_A) ←$ Encaps(cpk_A)
                m2 = (cpk_B, ct_A) ;  st_B = (seed_B, csk_B, K_A)
pass 3  A → B:  K'_A ← Decaps(csk_A, ct_A)         (abort on ⊥)
                (ct_B, K_B) ←$ Encaps(cpk_B)
                (K_SESSION, K_ENC^A, K_ENC^B) ← PRF(K'_A, K_B)
                c_seed^A := K_ENC^A ⊕ seed_A
                m3 = (id_A, ct_B, c_seed^A)
pass 4  B → A:  K'_B ← Decaps(csk_B, ct_B)         (abort on ⊥)
                (K_SESSION, K_ENC^A, K_ENC^B) ← PRF(K_A, K'_B)
                seed'_A := c_seed^A ⊕ K_ENC^A
                (pk_e^{A'}, ·) ← EKeyGen(cpk_A, seed'_A);  pk'_A := (t_c^A − t_e^{A'}, ρ_A)
                if CAVerf(id_A, pk'_A) ≠ 1: abort            # B authenticates A
                c_seed^B := K_ENC^B ⊕ seed_B;   accept K_SESSION
                m4 = (id_B, c_seed^B)
DeriveSS_A:     seed'_B := c_seed^B ⊕ K_ENC^B
                (pk_e^{B'}, ·) ← EKeyGen(cpk_B, seed'_B);  pk'_B := (t_c^B − t_e^{B'}, ρ_B)
                if CAVerf(id_B, pk'_B) ≠ 1: abort            # A authenticates B
                accept K_SESSION
DeriveSS_B:     K_SESSION (already accepted in pass 4)
```

实际实现（`KEX_AlgorithmInstance.c`），按 §4 预分发 cpk：
```
Init_A / Init_B (kex_init_self):
    coins ←DRNG 2λ/8 ;  (pk_U, sk_U) ← BW-KEM.KeyGen(coins)
    seed_U ←DRNG λ/8 ;  (pk_e, sk_e) ← EKeyGen(pk_U, seed_U)
    cpk_U := pk_U + pk_e (polyvec add, ρ_U kept);  csk_U := sk_U + sk_e
    pk := cpk_U ‖ pk_U        sk := csk_U ‖ sk_U        st := seed_U

pass 1  A → B:  (ct_B, K_B) ← Encaps(cpk_B)                     m1 = ct_B
                st_A = (seed_A, K_B)
pass 2  B → A:  K_B ← Decaps(csk_B, ct_B)
                (ct_A, K_A) ← Encaps(cpk_A)
                K_SESSION ‖ K_ENC^B ‖ K_ENC^A := XOF(K_B ‖ K_A, 3λ/8)
                c_seed^B := K_ENC^B ⊕ seed_B                    m2 = (ct_A, c_seed^B)
                st_B = (seed_B, K_SESSION, K_ENC^B, K_ENC^A)
pass 3  A → B:  K_A ← Decaps(csk_A, ct_A)
                K_SESSION ‖ K_ENC^B ‖ K_ENC^A := XOF(K_B ‖ K_A, 3λ/8)
                c_seed^A := K_ENC^A ⊕ seed_A                    m3 = c_seed^A
                st_A = (seed_A, K_SESSION, K_ENC^B, K_ENC^A)
                seed_B := K_ENC^B ⊕ c_seed^B                    # from m2
                (pk_e, ·) ← EKeyGen(cpk_B, seed_B);  pk'_B := cpk_B − pk_e
                if pk'_B ≠ pk_B (the second half of pkb): return −1
pass 4  B → A:  seed_A := K_ENC^A ⊕ c_seed^A
                (pk_e, ·) ← EKeyGen(cpk_A, seed_A);  pk'_A := cpk_A − pk_e
                if pk'_A ≠ pk_A (the second half of pka): return −1
                m4 = ε                                          # nothing is sent
DeriveSS_A / DeriveSS_B:  ss := st[λ/8 : 2λ/8]                  # K_SESSION
```

## 实现与规范对照

已检查：`params.h`（三个实例）、`kem.c`（FO）、`indcpa.c`（BW-PKE + `indcpa_keypair_ekeygen`）、`BWcoding.c`（PolyEncode/PolyDecode）、`symmetric-iccs.c` + `symmetric.h`（H/H1/XOF/PRF）、`KEX_AlgorithmInstance.c`（整个协议层）、`randombytes_api.c` 及随附的 `KAT_KEX.c` 驱动。

一致项：
- 三组基础参数在表 1 中的全部常量均见于 `params.h`：k = 2/4/4，N = 256/256/512，q = 3329，λ/8 = `SYMBYTES` = 16/32/64，η = (6,6,5)/(3,3,3)/(2,2,2)（C128 使用 `ETA_S/ETA_E/ETA_CT`，更高等级使用 `ETA1/ETA2`），d_u 始终为 10（`POLYVECCOMPRESSEDBYTES` = k·N·10/8），d_v = 4/5/6（`POLYCOMPRESSEDBYTES` = 128/160/384）。推导的 |pk| = 784/1568/3136 和 |ct| = 768/1440/2944 复现表 1。
- 编解码器选择符合表 2：C128 的 `BWcoding.c` 使用 `CODEC_BLOCK_COEFFS 8` / `CODEC_MESSAGE_BITS_PER_BLOCK 4`（BW8，µ0 = 4），RM(1,3) 生成器掩码为 {0x55, 0x0f, 0x3c, 0xf0}；C256/C512 提供 `encode_bw32` / `decode_bw32`，使用递归 `BDD_8`/`BDD_16`/`BDD` 解码器（BW32，µ0 = 32）。消息长度 (N/n)·µ0 = 128/256/512 位，与 `INDCPA_MSGBYTES`·8 一致。
- `kem.c` 完整实现图 2 的 FO 变换：去随机化封装、完整密文的重加密比较（`verify`）、通过常数时间 `cmov` 在 K' 与拒绝密钥 `rkprf(z, c)` 之间选择；使用隐式拒绝，无提前返回。
- `indcpa_keypair_ekeygen` 就是 `EKeyGen`：从*对方*打包公钥中读取 ρ（`memcpy(publicseed, pkprime+POLYVECBYTES, SYMBYTES)`），据此重新生成 A，并从显式种子采样 (s_e, e_e)，从而让组合密钥保持在同一 MLWE 实例内，符合图 2。
- 公钥与私钥两侧的组合构造均为普通多项式向量相加（对 `pk_s`+`pk_e` 和 `sk_s`+`sk_e` 执行 `polyvec_add`）；`extract_pk` 执行对应减法，ρ 原样复制。一致。
- **两侧身份检查均存在，判断方向也正确**：第 3 轮（A 验证 B）和第 4 轮（B 验证 A）均由恢复的种子重新计算 pk'，与对方静态密钥 `memcmp` 不同则返回 `KEX_VERIFY_FAILURE`（−1）。
- 所有协议随机性均经 `get_drng_bytes` → `get_random_number(&drng_algorithm, …)` 来自已播种 DRNG。`randombytes_api.c`（getrandom(2) / CryptGenRandom）被链接，仅因未使用的非去随机化 `crypto_kem_keypair`/`crypto_kem_enc` 引用它；任何可达路径均不使用操作系统熵。
- H、H1 及 PRF/XOF 使用 §4 指定的 NGCC SM3 辅助函数（C128 使用 `sm3hash(256)`；C256/C512 的 2λ 字节 G 输出使用 `pseudohash(512)`/`pseudohash(1024)`；矩阵/噪声 XOF 及 3λ/8 字节 PRF 输出使用 `pseudoXOF`）。

差异：
1. **(a)/(c) 消息调度重构有文档说明，但说明并不完整。** §4 确实说明在 NGCC 接口下，“假定双方在握手前已获得对方的静态公钥和组合公钥 cpk”，这解释了 cpk_A 和 cpk_B 从第 1、2 轮消失的原因（以及表 6 总长 1568 而表 4 为 3136 的原因）。但 §4 **未说明**其余消息也被重新排序：
   * 图 3 中 **B** 先封装（向 cpk_A，第 2 轮），**A** 后封装（向 cpk_B，第 3 轮）。实现则由 **A** 先封装（第 1 轮，`m1 = ct_B`），B 后封装（第 2 轮，`m2 = ct_A ‖ c_seed^B`）。
   * 图 3 在第 **4** 轮、B 执行 `CAVerf(id_A, pk'_A)` *之后*发送 `c_seed^B`。实现却在第 **2** 轮发送，此时 B 尚无任何关于 A 的认证证据。seed_B 的机密性仍成立（掩码 K_ENC^B 由 K_A 派生，而求 K_A 需要 csk_A），但图 3“认证后才披露”的顺序已消失。
   * 图 3 的第 4 轮消息为 `(id_B, c_seed^B)`；实现的第 4 轮**不发送任何内容**。身份从不传输，而是隐含在 ICCS 的 pk 参数中。
2. **(a) 实际偏离：`kex_generate_pass4_msg_b` 从不写入输出长度。** `KEX_AlgorithmInstance.c:248-251` 将 `stb_len_bytes`、`m4` 和 `m4_len_bytes` 转为 `(void)`，未赋值 `*m4_len_bytes` 或 `*stb_len_bytes` 就返回 1。随附的 `KAT_KEX.c` 恰好在记录循环前将 `m4_len_bytes = 0` 初始化一次（第 100 行），所以 KAT 记录 `M4_Len = 0`；其他调用方若传入未初始化的长度变量，会读取垃圾值，并从 `m4` 缓冲区按该长度输出十六进制。这直接违反 ICCS API 契约，并非风格问题。
3. **(a) `ID(pk)` 的实例化较弱：使用原始公钥前缀而非哈希。** `kem.c:31` 和 `kem.c:88` 中，`memcpy(…, pk, PREFIXHASHBYTES)` 正上方均有被注释的 `hash_h(…)`，所以送入随机预言机的“公钥标识符”就是**打包公钥的前 λ/8 + 1 字节**（17 / 33 / 65 字节）。注 2.1 允许确定性标识符，仅假设 ID(cpk) 的最小熵；诚实 t 的 136/264/520 位前缀满足此条件，因此在声明的证明*范围内*可以成立。但有三个规范未讨论的后果：(i) 对攻击者选择的密钥，ID 显然非单射且不抗碰撞，因此失去 FO 的多目标防护和任何密钥绑定（MAL-BIND / LEAK-BIND-K-PK）性质；(ii) 前缀完全落在打包 t 向量内，因此 **ID 完全不覆盖 ρ，即矩阵种子及整个 MLWE 实例**；(iii) `PREFIXHASHBYTES` 原样存于私钥中，而 FO 实现通常在此保存 H(pk)，因此私钥泄漏公钥的 17/33/65 字节明文前缀。改用已经随附的 `hash_h`，只需一行即可消除这三点。
4. **(a) 带有安全后果的概念偏离：“临时”密钥在初始化时生成，而非每个会话生成。** 图 3 第 1 轮在轮内写明“发起方 A **采样 seedA**”，使 (seed_A, sk_e^A) 成为会话级临时数据；协议的前向安全性正源于此（§3，“抵御秘密状态暴露下的被动攻击者”）。实现却在 `kex_init_a`/`kex_init_b`（`kex_init_self`）中生成全部 `seed_U`、`pk_e`、`sk_e`，以及由此得到的 `cpk_U`、`csk_U`，并存于 ICCS **长期** pk/sk 中。按 ICCS API，`kex_init_*` 是长期密钥生成调用，随后可多次执行各轮；遵循 API 语义的部署会在每个会话中复用同一 seed_U 和 sk_e^U，因而失去前向安全性。更直接地，返回的每个长期 `sk` 的前半部分为 `csk_U`：记录 `ct_B = m1` 和 `ct_A = m2[0..|ct|-1]` 后，若两方 API 长期密钥日后泄露，攻击者可计算 `K_B = Decaps(csk_B, ct_B)`、`K_A = Decaps(csk_A, ct_A)`，以及精确的历史 `K_SESSION = XOF(K_B || K_A)[0..lambda/8-1]`。`reproduce_pfs_break.c` 在清零双方会话状态后演示了这一点；仅使用真正静态密钥部分作为阴性对照。KAT 驱动每条记录重新执行 `kex_init_*`，因此 KAT 通过，测试无法发现缺陷。§4“握手前获得 cpk”的表述或许认可静态 cpk，但未讨论丧失会话级临时性的后果，且与图 3 所画流程无法一致。
5. **(a) 偏离：第 4 轮未成功时，B 也能输出会话密钥。** 图 3 要求 B 仅在 `CAVerf(id_A, pk'_A)` 通过后接受 K_SESSION。实现却在第 2 轮就将 K_SESSION 写入 `st_B`，`kex_derive_ss_b`（`:296-313`）无条件复制输出，完全忽略 `ma`、`pka` 和 `skb`，不执行检查。对 A 的认证仅体现在 `kex_generate_pass4_msg_b` 的返回值中。调用方若忽略该返回值，或跳过第 4 轮调用 `kex_derive_ss_b`，就会接受未经认证的会话。（对称地，`kex_derive_ss_a` 也忽略全部输入，但 A 至少在第 3 轮检查，ICCS 驱动会在该轮失败时终止。）
6. **(b)/(c) “解封装失败即终止”被静默替换为隐式拒绝。** 图 3 第 3、4 轮写明“若解封装失败，则终止”。`crypto_kem_dec` 总返回 0（隐式拒绝），因此第 2、3 轮的 `if (crypto_kem_dec(...) != 0) return KEX_API_CORE_FAILURE` 防护为死代码；篡改密文产生伪随机 K，之后在公钥绑定的 `memcmp` 处失败（若篡改 ct_B，则静默产生不一致的会话密钥）。隐式拒绝可以解释这一行为，但它并非图 3 的表述。
7. **（信息项）XOF 包装层中的无界 VLA。** `symmetric-iccs.c` 的 `kyber_iccs_xof_squeezeblocks` 在栈上分配 `uint8_t stream[state->squeezed_bytes + outblocks*XOF_BLOCKBYTES]`，每次挤出均重新派生整个前缀，因此矩阵生成复杂度为 O(len²)，栈用量随拒绝采样重试次数增长。结果正确（pseudoXOF 是计数器模式 SM3，具有前缀稳定性），但大小无界。
8. **（信息项）** 表 1 和表 3 各有八组参数，仅实现三组基础 BW 参数；pUAKE-BW（图 4）、增强参数、C384 及整个 AFS-KEM-ML 系列均缺失。

未验证：Barnes–Wall 编解码器（`BWcoding.c`，BW32 的递归 BDD 共 676 行）仅检查了块/µ0 常量及入口，未验证其是否为正确的 BW 格解码器；未逐系数检查 NTT/`basemul` 层和压缩常量；未重算表 1 的 δ/δ_AFS；未审查 §§5–6 的安全证明。逐行阅读针对 AFS_KEX_C128 树，并抽查 C256、C512 树中的 `params.h`、`symmetric-iccs.c` 和 `BWcoding.c`（这三个文件随实例变化；协议层 `KEX_AlgorithmInstance.c` 的结构相同）。
