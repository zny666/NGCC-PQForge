# kex-05 Loom：算法概要

[English](<pseudocode-en.md>)

经典*签名加 MAC*（SIGMA 风格）形态的四轮**双向认证**密钥交换：一次临时 KEM 交换提供机密性，对转录的长期签名提供认证，对身份的 MAC 提供身份绑定。临时 KEM 为 **Loom-KEM**，其 PKE 仅基于 Module-LWR（只有舍入，无显式误差向量），并对压缩公钥采用*随机提升*；它不使用 FO 变换，而封装为更轻量的 **IND-CPAF（“刚性”）KEM**：密文携带标签 `t = F_m(c)`，标签不匹配时解封装**显式拒绝**（返回 ⊥）。签名为 **Shuttle**（另一 NGCC 提交，基于格的哈希签名）。困难性：机密性依赖 Shifted-MLWR，认证通过 Shuttle 依赖 MSIS。

规范：`kex-05-spec.pdf`（58 页）。§2.2 AKE.KeyGen/Init/Respond/AuthInit/AuthResp/Confirm（算法 1–6）、§2.2.7 KEM（算法 7–15）、§2.3 对称组件 + KDF+（算法 16、表 3）、§2.4 表 2、4、5。英文。

## 参数

| 参数 | LoomKEX-128 | LoomKEX-256 | LoomKEX-512 | 含义 |
|---|---|---|---|---|
| KEM 实例 | Loom-KEM-128 | Loom-KEM-256 | Loom-KEM-512 | 表 2 |
| SIG 实例 | SHUTTLE-128 | SHUTTLE-256 | SHUTTLE-512 | 表 2 |
| \|µ\| = 8·len_ss | 128 | 256 | 512 | KEM 消息/共享秘密位数 |
| n | 128 | 256 | 512 | 环次数 |
| k | 5 | 4 | 4 | 模秩 |
| q | 3329 | 7681 | 7681 | 模数 |
| ⌈log2 q⌉ | 12 | 13 | 13 | sk 系数宽度 |
| η1, η2 | 3, 2 | 8, 4 | 10, 8 | s 和 r 的 CBD 宽度 |
| (d_t, d_u, d_v) | (9, 8, 4) | (10, 9, 4) | (11, 10, 4) | 压缩宽度 |
| DFR | 2^-19.7 | 2^-18.9 | 2^-24.8 | 表 5：**很高**，参见说明 |
| \| ek\ |, \| ct\ | | 752, 736 | 1312, 1344 | 2880, 2944 | 表 4 |
| \|σ\| | 1183 | 2417 | 5001 | 表 4 |
| MAC \ |τ\| = \| mk\ | | 16 | 32 | 64 | 表 4 / 表 3 |
| len_F（刚性标签） | 32 | 64 | 128 | 表 3（256/512/1024 位） |
| len_seed, \ |N_I\|=\|N_R\| | 32, 32 | 32, 32 | 64, 64 | 表 3 |
| SPI 的两半 s_I、s_R | 4 + 4 | 4 + 4 | 4 + 4 | 32 bits each (Alg. 2/3) |

长度（字节）：规范与构建出的参考库对比：

| 实例 | 规范轮数 | 实现轮数 | 规范 pk | 实现 pk | 规范 sk | 实现 sk | st_A / st_B | 消息总长 | 规范 ss | 实现 ss |
|---|---|---|---|---|---|---|---|---|---|---|
| LoomKEX-128 | 4 | 4 | (Shuttle) | 1264 | (Shuttle) | 2288 | 2657 / 2657 | 4038 | 16 | 16 |
| LoomKEX-256 | 4 | 4 | (Shuttle) | 1952 | (Shuttle) | 3680 | 4609 / 4609 | 7706 | 32 | 32 |
| LoomKEX-512 | 4 | 4 | (Shuttle) | 3648 | (Shuttle) | 7104 | 9665 / 9665 | 16170 | 64 | 64 |

`pk`/`sk` 是 Shuttle 验证/签名密钥；本规范未规定其长度（交由 Shuttle 提交 [16] 说明），因此无可比较的规范值。凡可从规范推导的长度均核对通过：
`|ek| = d_t·k·n/8 + len_seed` = 752/1312/2880（表 4），
`|ct| = (d_u·k + d_v)·n/8 + len_F` = 736/1344/2944（表 4）。
报告的 `total_msg` 为本实现布局下四条线上消息之和：
`|m1| = 8 + len_seed_nonce + |ek|`，`|m2| = 8 + |N| + |ct|`，
`|m3| = |m4| = 2 + 32 + 2 + |σ| + |τ|` → 792+776+1235+1235 = 4038，
1352+1384+2485+2485 = 7706，2952+3016+5101+5101 = 16170（三组均精确复现）。
`st` 为序列化上下文（见下文），其打包长度也复现 2657/4609/9665。

**表 2 的“总带宽”列不符合自身脚注。** 脚注写 `|ek| + |ct| + 2|σ|`，计算得到 3854 / 7490 / 15826，但表中印为 3870 / 7522 / 15986，多出 16 / 32 / **160**。前两项差值等于 |τ|，第三项不等于表 4 中任何值，因此至少 512 行有误。

**DFR 说明。** 表 5 的解密失败率仅为 2^-19.7 … 2^-24.8，算法 4 第 6 行将解封装失败转为显式会话终止。因此大约每 10^6 次诚实握手中有 1 次（等级 1）终止并需重试。规范公开说明此事（§1、§3.3），称这是为激进压缩有意作出的权衡，但它远超通常 ≤2^-128 的 KEM 惯例；评估时应将这一性质与安全声明分别考量。

**已复现（`kex-05-1`）。** 使用提交的优化版完整 AKE 实现进行确定性搜索，在第 136129 次试验发现一次于第 3 轮终止的诚实 LoomKEX-256 交换。单独提交的标量参考实现产生相同的密钥、状态、第 1/2 轮消息和 `-3` 刚性解封装失败。参见 `../security/LOOM_FAILURE_SEARCH.md` (`../security/LOOM_FAILURE_SEARCH.md`) 及已保存的完整见证。

**临时密钥复用（`kex-05-2`）。** 证明要求每个临时密钥只能观察一次，但序列化状态 API 本身不保证此条件。在选择的第 2 轮调用前后恢复相同的第 1 轮状态，可得到可复用的解码边界预言机。完整利用在 4,532 次第 3 轮查询中恢复全部 1,024 个 LoomKEX-256 临时秘密系数，解封装诚实响应方密文，并预测最终 AKE 共享秘密。该结果明确以快照回滚、状态克隆或并发求值为条件；严格线性、不可撤销地提交首个接受查询的部署不被此见证攻破。公开见证由 [`exploit` Makefile 目标](Makefile) 构建。

## 伪代码

### Loom-KEM：MLWR PKE 上的 IND-CPAF（“刚性”）KEM（算法 7–9）
```
KGen():  (ek, dk) = Loom.CPAPKE.KeyGen()                 # dk = Encode_{⌈log2 q⌉}(ŝ)
Encap(ek):
    m, r ←$ {0,1}^{8·len_ss}
    c = Loom.CPAPKE.Enc(ek, m; r)
    t = F_m(c)                                           # rigidity tag, m used as the key
    return (ct = c ‖ t,  K = G(m))
Decap(dk, ct = c ‖ t):
    m' = Loom.CPAPKE.Dec(dk, c)
    if m' = ⊥ or F_{m'}(c) ≠ t:  return ⊥                # EXPLICIT rejection, no FO
    return K = G(m')
```
底层 PKE 与 kem-39 Weaver 相同，均为仅舍入构造：KeyGen 计算 `t = NTT^-1(Â ∘ ŝ)`，**没有误差向量**，并发布 `Compress_q(t, d_t) ‖ seedA`；Enc 使用*随机化* `Inv(t', d_t; PRF(seed1, ctr))`（算法 12）提升压缩公钥，而非规范的 Decompress，采样 r ← CBD_η2，输出 `Compress(NTT^-1(Â^T∘r̂), d_u)` 和 `Compress(v0 + MsgEncode(µ), d_v)`；Dec 使用确定性的 Decompress 和 MsgDecode（算法 10、11、13、14、15）。

### KDF+（算法 16）
```
SS  = KDF(K, salt ‖ 0x01)          with salt = N_I ‖ N_R
mkI = KDF(K, SS  ‖ salt ‖ 0x02)
mkR = KDF(K, mkI ‖ salt ‖ 0x03)
```

### Loom-AKE：轮次结构（算法 1–6，4 轮）

规范定义 **4 轮**；OBSERVED 报告 `passes=4`。一致。

```
Init_A / Init_B  (AKE.KeyGen, Algorithm 1)
    (vk_U, sk_U) ← SIG.KGen(1^λ)                  # Shuttle long-term identity key
    st_U ← ε                                      # no session state yet

pass 1  I → R   (AKE.Init, Algorithm 2)
    s_I ←$ {0,1}^32 ;  N_I ←$ {0,1}^256
    (ek, dk) ← KEM.KGen(1^λ)                      # EPHEMERAL KEM key pair
    s' = s_I ‖ 0                                  # "half-open" SPI
    msg_{I,1} = (s', ek, N_I)
    st_I = (msg_{I,1}, dk)

pass 2  R → I   (AKE.Respond, Algorithm 3)
    s_R ←$ {0,1}^32 ;  N_R ←$ {0,1}^256
    (s', ek, N_I) ← msg_{I,1}
    (K, ct_kem) ← KEM.Encap(ek)
    s = s_I ‖ s_R                                 # SPI completed
    msg_{R,1} = (s, ct_kem, N_R)
    st_R = (msg_{I,1}, msg_{R,1}, K)

pass 3  I → R   (AKE.AuthInit, Algorithm 4)
    ensure s'(s_I) == s(s_I)
    K' ← KEM.Decap(dk, ct_kem)
    if K' = ⊥: return ⊥                           # rigid failure -> abort the session
    (SS, mk_I, mk_R) ← KDF+(K', N_I ‖ N_R)
    DTBS_I = "0" ‖ (s_I, s_R) ‖ ek ‖ ct_kem
    σ_I ← SIG.Sign(sk_I, DTBS_I)
    τ_I ← MAC(mk_I, "0" ‖ (s_I, s_R) ‖ ID_I)
    msg_{I,2} = (ID_I, σ_I, τ_I)
    st'_I = (msg_{R,1}, SS, mk_R)

pass 4  R → I   (AKE.AuthResp, Algorithm 5)     # final pass
    (SS, mk_I, mk_R) ← KDF+(K, N_I ‖ N_R)
    DTBS_I = "0" ‖ (s_I, s_R) ‖ ek ‖ ct_kem
    if SIG.Verify(vk_I, DTBS_I, σ_I) ≠ 1
       or MAC(mk_I, "0" ‖ (s_I,s_R) ‖ ID_I) ≠ τ_I:  return ⊥
    DTBS_R = "1" ‖ (s_I, s_R) ‖ ct_kem ‖ ek        # note the swapped ek/ct order
    σ_R ← SIG.Sign(sk_R, DTBS_R)
    τ_R ← MAC(mk_R, "1" ‖ (s_I, s_R) ‖ ID_R)
    msg_{R,2} = (ID_R, σ_R, τ_R)                   # R accepts SS here

DeriveSS_A  (AKE.Confirm, Algorithm 6)
    DTBS_R = "1" ‖ (s_I, s_R) ‖ ct_kem ‖ ek
    if SIG.Verify(vk_R, DTBS_R, σ_R) ≠ 1
       or MAC(mk_R, "1" ‖ (s_I,s_R) ‖ ID_R) ≠ τ_R:  return ⊥
    return SS

DeriveSS_B
    return SS                                      # already accepted at the end of pass 4
```

## 实现与规范对照

已检查：`loom/params.h`、`loom/kemparams.h`、`loom/sigparams.h`、`loom/loom.c`（算法 1–6）、`loom/prf_mac.c`（KDF+、MAC）、`loom/state_serialize.c`、`loom/KEX_LoomKEX-128.c`（ICCS 映射）、`kem/kem_cpaf.c`（算法 7–9）、`kem/indcpa.c` + `kem/poly_invq.c` + `kem/msgenc.c`（算法 10–15）、`loom/symmetric.h` + `loom/symmetric-iccs.c`。构建选择 `-DLOOM_MODE=N`、ICCS SM3 对称路径（`symmetric-iccs.c`，排除 `fips202.c`/`symmetric-shake.c` 和 OpenSSL `rng.c`），以及标量参考 KEM/SIG 核心。

一致项：
- **三组参数的表 5 全部参数均符合** `kemparams.h`：n = 128/256/512，k = 5/4/4，q = 3329/7681/7681，η1 = 3/8/10，η2 = 2/4/8，(d_t,d_u,d_v) = (9,8,4)/(10,9,4)/(11,10,4)，|µ| = 128/256/512 位。`WEAVER_TAGBYTES` = 32/64/128 等于表 3 的 len_F，`LOOM_MACBYTES` = 16/32/64 等于表 4 的 |τ|，`LOOM_NONCEBYTES` = 32/32/64，种子长度符合表 3，`LOOM_SPIHALFBYTES` = 4 符合算法 2–3 的 32 位 SPI 半部。推导的 |ek| 和 |ct| 精确复现表 4。
- 刚性 KEM 原样实现算法 7–9：`crypto_kem_enc_derand` 写入 `ct = c ‖ F_m(c)`，以 m 为前缀实现带密钥 `F`，设 `K = G(m)`；`crypto_kem_dec_rigid` 重算标签，经常数时间 `verify()` 比较，**失配时返回 −1**，即显式拒绝而非隐式拒绝。`LOOM_KEM_SKBYTES` = ⌈log2 q⌉·k·n/8 = 960/1664/3328。
- **两次签名验证和两次 MAC 验证均存在，顺序正确，判断未反向**（`loom.c` 中的 `loom_auth_ver`：解析 → 比较对端 ID → `crypto_sign_verify` → 仅响应方派生 PRF 密钥 → `loom_mac_verify`）。`loom_mac_verify` 使用常数时间 XOR 累积比较。
- **状态机确实强制协议顺序。** 每轮将上下文打包为带版本的二进制块（`"LSTA"`、版本、套件、角色、阶段），并按*预期*角色和阶段解包；`loom_kex_ctx_unpack` 拒绝错误的魔数、版本、套件、角色或阶段，`crypto_loom_finalize` 仅在 `ctx->state == 4` 时允许完成，否则拒绝。因此，第 4 轮签名和 MAC 检查未成功时，`kex_derive_ss_b` 无法输出会话密钥；这里不存在 kex-02 的失败模式。各路径均安全擦除上下文（`loom_kex_ctx_secure_wipe`）。
- 四处使用的角色/标签字节均正确：签名使用 `1 − initiator`，验证使用 `initiator`，因此 I 总在 "0" 下签名、R 总在 "1" 下签名；`ek ‖ ct` 与 `ct ‖ ek` 的交换完全符合算法 4、5。
- 所有随机性均来自已播种 DRNG：`loom.c:16` 将 `randombytes()` 定义为调用 `get_random_number(&drng_algorithm, …)`；`loom/rng.c` 中的 OpenSSL AES-CTR-DRBG 未被编译。

差异：
1. **(a) 编码不符合规范：DTBS 将 SPI 放在角色标签之前。** 算法 4、5 定义 `DTBS_I = "0" ‖ (s_I,s_R) ‖ ek ‖ ct` 和 `DTBS_R = "1" ‖ (s_I,s_R) ‖ ct ‖ ek`。`loom.c` 的 `build_DTBS`（第 33–64 行）却写入 **`SPI ‖ role ‖ …`**，先 SPI，再单字节标签。函数下方三行的自身注释写 `sig_msg = 0 | SPI | (ek, ect)`，即代码与自己的文档矛盾。MAC 输入（`mac_compute_loc`）*确实*遵循规范顺序（`role ‖ SPI ‖ ID`），所以两者彼此也不一致。签名和验证之间自洽，协议可以运行，但忠于规范的对端会在每次签名检查时失败。
2. **(a) 编码不符合规范：KDF+ 交换了链接值与密钥。** 算法 16 为 `mkI = KDF(K, SS ‖ salt ‖ 0x02)`、`mkR = KDF(K, mkI ‖ salt ‖ 0x03)`。若 KDF 实例化为 `XOF(key ‖ msg)`，对应 `XOF(K ‖ SS ‖ salt ‖ 0x02)`。但 `prf_mac.c` 的 `loom_prf_derive` 计算 `XOF(SS ‖ K ‖ N_I ‖ N_R ‖ 0x02)` 和 `XOF(mkI ‖ K ‖ N_I ‖ N_R ‖ 0x03)`，K 与链接值被交换。（首个输出 `SS = XOF(K ‖ salt ‖ 0x01)` 一致。）注意，**§2.3 的正文原本就与算法 16 矛盾**：正文给出不链接的 `mkI = KDF(K, salt‖0x02)`、`mkR = KDF(K, salt‖0x03)`，因此必须先修正规范，才能定义符合性。
3. **(a) 硬编码常量：身份是字面字符串 "initiator" 和 "responder"。** `KEX_LoomKEX-128.c:19-22` 定义 `ID_INITIATOR "initiator"` / `ID_RESPONDER "responder"`，每次 `crypto_loom_*` 调用均将其作为本方 ID 和预期对端 ID。τ_I/τ_R 本应提供的身份绑定（算法 4、5、6）因此认证的是编译期常量，而非参与方。ICCS KEX 接口没有身份参数，必须使用某种替代值；缺陷在于 `loom.c` 完整支持调用方提供 ID（`crypto_loom_initialize_state(..., idself, idlen)`、`LOOM_MAX_IDBYTES`），包装层却弃用此能力。复制该包装层的使用者得不到身份绑定。
4. **(a) 自行声明的线上格式偏离。** `params.h` 定义 `LOOM_SIGLENBYTES 2`，注释为“LOOM_DISPUTE：2 字节签名长度前缀；AKE PDF 线上格式未规定”；`prf_mac.c` 标注“LOOM_DISPUTE：AKE PDF 未命名具体 PRF；选择 SHAKE256”。因此 msg3/msg4 为 `idlen(2) ‖ ID(32, zero-padded) ‖ siglen(2) ‖ σ(|σ|_max, zero-padded) ‖ τ`，其中 ID 和签名补零，而规范消息仅为 `(ID, σ, τ)`。`LOOM_MAX_IDBYTES` 另被限制为 32（8191 上界被注释）。规范未说明这些安排。
5. **(a) `indcpa_enc` 的 PRF 计数器复用：继承自共享 Weaver 核心。** 算法 11 第 3–5 行只为提升使用一个计数器值（`ctr = 0`，然后 `ctr++`），让 r[i] 使用 1..k。`kem/indcpa.c:351` 调用 `polyvec_invq(&pkpv, coins, nonce++)`；被调用函数针对每个模组件递增*自己的副本*，消耗 nonce 0..k−1（拒绝重启时更多），而调用者的 nonce 仅增至 1。随后 `indcpa.c:365` 的 CBD 循环从 PRF(coins, 1..k) 抽取 r[0..k−1]。因此 PRF 子流 1..k−1 被使用**两次**：一次用于 t_lift 的组件 1..k−1 的随机提升，一次用于秘密 CBD 噪声 r[0..k−2]。诚实运行中两者均保密，所以并非立即攻破，但破坏了算法 12 均匀性论证假设的独立性，并使代码与忠于规范的重新实现不兼容。（与 kem-39 Weaver 中发现的缺陷相同，二者的 `indcpa.c` 为同一文件。）
6. **(b) 规范笔误：算法 7、10 中的 "12"。** 两者将私钥写为 `B^{12·k·n/8}` / `Encode_12(ŝ)`，但等级 3、5 的 q = 7681 需要 13 位。实现正确使用 `WEAVER_QBITS` = 12/13/13，得到 `LOOM_KEM_SKBYTES` = 960/1664/3328。规范应写 ⌈log2 q⌉。规范还使用 `Encode_d`、`Decode_d`、`Compress_q` 和 `Decompress_q`，却未定义。两点均已于 2026-11-20 在 [PKC Forum](https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/AR3GPCG2J7HUJFQQSEWDI5J5MB6TCIYG/) 提出。
7. **(a) 等级 1 的小幅长度偏离：加密随机币为 32 字节，而非 len_ss。** 算法 8 第 1 行写 `m, r ←$ {0,1}^{8·len_ss}`，即等级 1 各为 16 字节。`kemparams.h:87` 设 `WEAVER_KEM_DERAND_COINBYTES = WEAVER_INDCPA_MSGBYTES + WEAVER_SYMBYTES` = 16 + **32**，所以 r 为 32 字节。等级 3、5 中 len_ss = len_seed，因此相符。这没有削弱安全性（随机性更多），但声明的封装随机性有误。
8. **(b) G 与 F 之间没有域分离。** 表 3 将其列为不同原语，但 `kem_cpaf.c` 将两者实例化为无标签的同一 XOF：`K = XOF(m, len_ss)` 和 `t = XOF(m ‖ c, len_F)`。仅因输入长度不同，且底层 SM3 计数器 XOF 进行长度填充，二者才无输入碰撞。增加单字节域标签可使这一性质成为明确保证，而非偶然结果。
9. **（信息项）`loom_prf_derive` 中潜在的长度混淆。** 第三次派生用 `LOOM_KEM_SSBYTES` 作为长度复制 `mki`，但 `mki` 是 `LOOM_MACBYTES` 缓冲区（`prf_mac.c`）。三组随附实例中两者相等（16/16、32/32、64/64），目前不溢出，但未来任何 |mk| < |K| 的套件都会越界读取。
10. **（信息项）库内调试输出。** ICCS 包装层在每条失败路径（`KEX_LoomKEX-128.c`）向 stdout 打印 `**Error: …`，包括认证失败；这既泄漏失败原因细节，也会在生产构建中污染 KAT 驱动的 stdout。

未验证：完全未审查 `sig/` 下的 Shuttle 签名核心（拒绝采样、`irs.c`、`rans.c`、`approx_exp.c`/`approx_log.c`），本规范交由独立 Shuttle 提交说明；仅按共享 kem-39 分析抽查 Barnes-of-Weaver MsgEncode/MsgDecode 和 `invq` 表；未重算表 5 的 DFR；检查了使用 64 字节块的 HMAC-over-pseudoXOF 的结构正确性（`0x36`→`0x6a` 再异或确实得到 0x5c opad），未验证不可区分性。仅逐行阅读 LoomKEX-128 树。
