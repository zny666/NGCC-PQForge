# sign-20 Qingluan (青鸾 / Qing Luan)：算法概要

[English](pseudocode-en.md)

基于编码的签名，源自阶为 7 的乘法子群 E = ⟨2⟩ ⊂ F*_127 上的受限综合译码问题（R-SDP）：给定 H ∈ F_p^{(n−k)×n} 和 s，寻找满足 eH^T = s 的 e ∈ E^n。该方案明确重新实例化 **CROSS-RSDP** 的 5 轮 MPC-in-the-Head Σ 协议，通过 t 个固定重量并行轮次上的 Fiat–Shamir 变换实现非交互性，所有哈希/XOF/DRBG 均采用 SM3（GB/T 32905-2016）而非 SHAKE。**没有参与方数量 N，也没有 GGM 种子树**：每轮可靠性约为 1/2，t 个公开种子/承诺直接发送（“快速风格”），因此签名较大。全部承诺和消息摘要均加盐（eTCR）。

规范：`sign-20-spec.pdf`（25 页，英文；另附中文 `中文资料/Basic information.pdf`）。算法文本位于 §1.7（KeyGen）、§1.8（Sign）、§1.9（Verify）、§1.10（种子）、§1.11（参数）、§1.12（大小）；§2.2 给出参数依据。

## 参数

规范 §1.11 表（各等级 p、z、g 均固定，与 CROSS-RSDP 相同）。

| 参数 | QingLuan-128 | -256 | -384 | -512 | 含义 |
|---|---|---|---|---|---|
| p | 127 | 127 | 127 | 127 | 基础域 F_p（7 位） |
| z = \|E\| | 7 | 7 | 7 | 7 | 受限子群的阶 |
| g | 2 | 2 | 2 | 2 | 生成元，E = {1,2,4,8,16,32,64} |
| n | 127 | 251 | 370 | 491 | 码长 |
| k | 76 | 150 | 221 | 293 | 码维度（码率 ≈ 0.596） |
| r = n−k | 51 | 101 | 149 | 198 | H = [V \ 的行数| I_r] |
| t | 256 | 512 | 763 | 1018 | 并行 FS 轮数（tau） |
| w | 212 | 424 | 631 | 842 | chall2 ∈ B(t,w) 的重量 |
| λ | 128 | 256 | 384 | 512 | 安全参数 |
| SEED_BYTES | 16 | 32 | 48 | 64 | λ/8 |
| SALT/HASH_BYTES | 32 | 64 | 96 | 128 | 2λ/8 |
| HASH_PIPES | 1 | 2 | 3 | 4 | ⌈2λ/256⌉ 条 SM3 管线 |
| 声称的安全性 | 128 | 256 | 384 | 512 | 经典位数（§2.2.6：原始伪造强度 128.8 / 257.2 / 384.3 / 512.1；声称量子 = 经典/2） |

大小（字节），规范 §1.12 与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| QingLuan-128 | 77 | 77 | 32 | 32 | 18,720 | 18,720 | 是 |
| QingLuan-256 | 153 | 153 | 64 | 64 | 74,248 | 74,248 | 是 |
| QingLuan-384 | 227 | 227 | 96 | 96 | 164,940 | 164,940 | 是 |
| QingLuan-512 | 302 | 302 | 128 | 128 | 292,816 | 292,816 | 是 |

规范大小公式（§1.12），已独立计算全部四个等级并精确复现实测值：

```
|pk|  = 2λ/8 + ceil(r*7/8)
|sk|  = 2λ/8                                   (a single Seed_sk)
|sig| = Salt + 2*Hash + w*Seed + w*Hash + (t-w)*( ceil(n*7/8) + ceil(n*3/8) + Hash )
```

## 伪代码

### KeyGen（规范 §1.7）
```
 1  Seed_sk  <- DRBG(2λ/8)                                   # sk = Seed_sk, nothing else
 2  (Seed_e, Seed_pk) <- XOF(DOMAIN_EXPAND_SK=0x00 || Seed_sk)   # 2λ/8 bytes each
 3  V  <- XOF-F_p^{r×k}(DOMAIN_MATRIX=0x01 || Seed_pk);  H = [ V | I_r ]
 4  eta <- XOF-F_z^n(DOMAIN_ERROR=0x02 || Seed_e)            # 3-bit rejection, accept < 7
 5  e_j = g^{eta_j} in E                                     # constant-time table lookup
 6  s = e H^T = V*e_A^T + e_B  in F_p^r
 7  pk = Seed_pk || pack_7(s);   sk = Seed_sk
 8  erase eta, e, V, s
```

### Sign（规范 §1.8，阶段 1–5）
```
 1  (eta,H) <- ExpandSK(Seed_sk); e = g^eta; s = eH^T; pk = Seed_pk||pack(s)
 2  pk_hash = Hash(pk)                                      # BUFF-style key binding
 3  Salt <- {0,1}^{2λ};  Seed <- {0,1}^{λ}
 4  digest_Msg = Hash(DOMAIN_MSG=0x0A || Salt || pk_hash || m)     # eTCR
 5  Seed[1..t] <- XOF(DOMAIN_SEEDLEAVES=0x03 || Seed || Salt)      # §1.10: no GGM tree
 6  for i = 1..t:                                                  # dom = i + c, c = 2t-1
 7      (eta'[i], u'[i]) <- XOF(DOMAIN_ROUND=0x04 || Seed[i] || Salt || dom)  # F_z^n, F_p^n
 8      v[i]  = eta - eta'[i]  (mod z);  vE[i] = g^{v[i]};  e'E[i] = g^{eta'[i]}
 9      u[i]  = vE[i] * u'[i]  (componentwise);  s'[i] = u[i] H^T
10      cmt0[i] = Hash(DOMAIN_CMT0=0x05 || s'[i] || v[i] || Salt || dom)
11      cmt1[i] = Hash(DOMAIN_CMT1=0x06 || Seed[i] || Salt || dom)
12  digest_cmt0 = Hash(0x07||cmt0[1..t]); digest_cmt1 = Hash(0x08||cmt1[1..t])
13  digest_cmt  = Hash(0x09 || digest_cmt0 || digest_cmt1)
14  digest_chall1 = Hash(DOMAIN_CHALL1=0x0B || digest_Msg || digest_cmt || Salt)
15  chall1 <- XOF-(F_p^*)^t(0x0C || digest_chall1 || t+c)         # one nonzero scalar / round
16  for i = 1..t:  y[i] = u'[i] + chall1[i] * e'E[i]  in F_p^n
17  digest_chall2 = Hash(DOMAIN_CHALL2=0x0D || y[1..t] || digest_chall1)
18  chall2 <- XOF-B(t,w)(0x0E || digest_chall2 || t+c+1)          # fixed weight w
19  sigma = Salt || digest_cmt || digest_chall2
20          || { Seed[i] : chall2[i]=1 }          # Path,  w * SEED_BYTES
21          || { cmt0[i] : chall2[i]=1 }          # Proof, w * HASH_BYTES
22          || { pack_7(y[i]) || pack_3(v[i]) || cmt1[i] : chall2[i]=0 }   # t-w responses
```

### Verify（规范 §1.9）
```
 1  parse pk -> Seed_pk, s = unpack(.); expand V, H = [V|I_r]
 2  reject unless |sigma| is exactly the fixed length; parse the five fields
 3  pk_hash, digest_Msg, digest_chall1, chall1 recomputed as in Sign; chall2 from digest_chall2
 4  for i = 1..t:
 5      if chall2[i]=1:  cmt1[i] = Hash(0x06||Seed[i]||Salt||dom);
 6                       (eta'[i],u'[i]) from Seed[i]; y[i] = u'[i] + chall1[i]*g^{eta'[i]};
 7                       cmt0[i] taken from Proof
 8      else:            read (y[i], v[i], cmt1[i]); CHECK v[i] in F_z^n else reject;
 9                       y'[i] = g^{v[i]} * y[i];  s'[i] = y'[i]H^T - chall1[i]*s;
10                       cmt0[i] = Hash(0x05||s'[i]||v[i]||Salt||dom)
11  digest_cmt' = Hash(0x09||Hash(0x07||cmt0[1..t])||Hash(0x08||cmt1[1..t]))
12  digest_chall2' = Hash(0x0D || y[1..t] || digest_chall1)
13  accept iff digest_cmt == digest_cmt' AND digest_chall2 == digest_chall2'  (constant time)
```

### 哈希（规范 §1.5）
```
Hash(msg) = SM3(0x00||msg) || SM3(0x01||msg) || ... || SM3(byte(P-1)||msg), P = ceil(2λ/256)
            truncated to 2λ/8 bytes;  P = 1 (λ=128) uses plain SM3 with NO prefix byte.
XOF: absorb with the multi-pipe hash -> key; squeeze O_i = SM3(key || BE32(i)).
DRBG: SM3 Hash-DRBG (GM/T 0005), 32-byte seed, auto-reseed every 1024 outputs.
```
规范自身明确说明的限制：多管线将原像/第 2 原像/TCR 强度扩展至 2λ 位，但**不能**将抗碰撞性提升至约 2^128 以上（Joux 多重碰撞），因此普遍使用盐。

## 实现与规范对照

已对照原始提交归档中的参考源码检查，路径为 `Implementations and Test_Vectors/Implementations/Reference_Implementation/QingLuan-<lvl>/`（`include/params.h`、`include/api.h`、`src/keygen.c`、`src/sign.c`、`src/verify.c`、`src/mpc.c`、`src/rsdp.c`、`src/restr.c`、`api_pkc/SIG_AlgorithmInstance.c`）。

- **参数抽查。** 已检查 `include/params.h` 第 64–151 行全部四个等级的 (p, z, g)、(n, k, r)、(t, w) 和字节长度：各值均与 §1.11 表一致（例如 -512：`PARAM_N 491`、`PARAM_K 293`、`PARAM_R 198`、`PARAM_TAU 1018`、`PARAM_W 842`）。`PARAM_C = 2*PARAM_TAU - 1` 对应 c = 2t−1。
- **大小。** `QINGLUAN_SIG_BYTES`（params.h:177）直接对应 §1.12 公式；导出的 `sig_get_{pk,sk,sn}_len_bytes()` 返回这些宏，上表全部 12 个规范/实现大小单元格一致。任何等级均无大小偏差。
- **域分隔。** 全部 16 个标签 `DOMAIN_EXPAND_SK`..`DOMAIN_COMMIT`（params.h:204–219）与 §1.6 表逐字节一致（0x00..0x0F），`src/mpc.c` 在 §1.8 指定的位置准确吸收标签和 16 位小端实例常量（i+c、t+c、t+c+1）。
- **验证端范围检查。** `rsdp_unpack_fz`（src/rsdp.c:~227）强制 v[i] < z，对应 §1.9 的受限性检查；`rsdp_unpack_fp` 强制 y[i] < p。两者还拒绝非零填充位（`pad_bits_zero`），即实现比规范更严格地强制规范编码，与 `security_findings.md` 中“未发现平凡可塑性”结论一致。首先检查固定签名长度（`verify.c:47`）。
- **偏差 (c)，形式/等价差异：种子叶推导。** §1.10 写作 `Seed[i] = CSPRNG(DOMAIN_SEEDLEAVES || Seed || Salt || i)`，每个索引单独扩展；`src/sign.c:74–81` 却一次吸收 `DOMAIN_SEEDLEAVES || Seed || Salt`，提取连续的 `t * SEED_BYTES` 流，再切分为 t 个叶子。独立性性质相同，但 §1.10 字面公式包含的索引与代码推导叶子的方式不同。§1.8 阶段 1 的描述较宽松且与实现一致，因此这是规范内部不一致，而非代码缺陷。
- **观察（并非偏差）。** `include/params.h:29–47` 包含用于 TDD 的 `QL_TOY` 参数组（`QingLuan-TOY`，n=12, k=6, t=8, w=5，`QINGLUAN_SECURITY 8`）。它受 `#ifdef QL_TOY` 保护，而 NGCC Makefile 从不定义该宏，因此我们的构建无法选中它；各实例目录还在 params.h:4–6 自行定义对应等级，使 Makefile 的 `-DQINGLUAN_<lvl>` 冗余但一致。
- **观察。** 规范自身 §2.2.2（以及 params.h:53–55 头部注释）承认 384/512 的 (n,k) 是 CROSS R-SDP cat-1/cat-5 码的*线性外推*，并非独立分析的参数；§2.2.3 未采用 CROSS 的“+5”加成，留下约 5 位伪造裕量。此处未验证，估计工作在 `security_findings.md` 中列为 `not_tested`。
- **未验证（受时间限制）。** `api_pkc/hash_adapter.c` 和 `api_pkc/drng.c` 中 SM3 多管线/XOF/DRBG 的字节级行为、§2.4.2 的常数时间声明，以及完整签名/验证记录吸收差异。据 `RESULTS.md` / `security_findings.md`，全部四个实例 KAT 一致性通过。
