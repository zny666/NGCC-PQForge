# sign-04 CEDRUSα (CEDRUS-alpha)：算法概要

[English](pseudocode-en.md)

在 SPHINCS+/SLH-DSA 框架中以 SM3 实例化的无状态哈希签名：由 XMSS 树构成的 `d` 层超树，叶节点为*非均匀* WOTSα 一次性密钥，底部采用 FORC 有限次方案（FORS 树的叶位于短哈希链末端），用于随机化哈希后签名范式。安全性仅依赖 SM3 派生的 `F, H, T_l, PRF, PRF_MSG, H_MSG` 的（第 2）原像 / 碰撞抗性；规范明确警告（第 36 页），它*假设* `XOF_SM3(·,8n)` 提供 8n 位安全性，并忽略 SM3 已知的 Merkle–Damgård 问题。

规范：`sign-04-spec.pdf`（53 页，英文），第 1 章 §§1.2–1.11，算法 1–21。声称与 SLH-DSA/SPHINCS+ 有两处差异（§2.2、§5.1）：(i) WOTSα *非均匀*，每条链 `j` 有自己的长度 `w_j`，消息通过恒定和编码 `τ_w^cs = ρ_w^cs ∘ Int`（算法 3）映射，而非 base-`w` 数字加校验和，因此无需校验和链；(ii) FORC 替代 FORS，每个 FORS 叶是长度 `w'` 的哈希链末端，每棵树额外的 `log2 w'` 个摘要位选择签名者公开到链上何处，在不增加签名大小的情况下新增 `k·log2 w'` 个签署消息位。

## 参数

| 参数 | 160s | 160f | 256s | 256f | 384s | 384f | 512s | 512f | 含义 |
|---|---|---|---|---|---|---|---|---|---|
| n | 20 | 20 | 32 | 32 | 48 | 48 | 64 | 64 | 哈希输出 / 节点大小（字节） |
| h | 68 | 66 | 67 | 65 | 65 | 65 | 65 | 66 | 超树总高度 |
| d | 9 | 17 | 9 | 14 | 8 | 12 | 8 | 11 | XMSS 层数 |
| a | 10 | 7 | 12 | 8 | 12 | 10 | 13 | 10 | FORC 子树高度 |
| k | 16 | 28 | 23 | 45 | 38 | 51 | 47 | 66 | FORC 子树数 |
| w | [49]²×[48]²⁸ | [18]³⁵×[17]⁵ | [46]⁷×[45]⁴¹ | [18]⁶³ | [22]⁷⁰×[21]¹⁸ | [30]⁶¹×[29]¹⁹ | [36]⁴⁹×[35]⁵² | [28]²⁷×[27]⁸² | 逐链 Winternitz 向量 |
| w′ | 8 | 4 | 4 | 2 | 4 | 2 | 4 | 4 | FORC 叶链长度 |
| len | 30 | 40 | 48 | 63 | 88 | 80 | 101 | 109 | WOTSα 链数 |
| 声称的安全性 | 160 | 160 | 256 | 256 | 384 | 384 | 512 | 512 | 经典安全位数（量子为其一半） |

派生量：`cs = ⌊Σ(w_j−1)/2⌋`、`m = ⌈k(a+log₂w′)/8⌉ + ⌈(h−h₀)/8⌉ + ⌈h₀/8⌉`。规范定义逐层高度 `h = (h₀,…,h_{d−1})` 且 `Σhᵢ = h`，却**从未给出取值**；实现固定 `h₀..h_{k−1} = ⌊h/d⌋+1`，其余 `= ⌊h/d⌋`，其中 `k = h − d⌊h/d⌋`（`sign.c:133-139`）。

大小（字节）：规范（表 1.1）与已构建参考库的对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| CEDRUSALPHA-160s | 40 | 40 | 80 | 80 | 10300 | 10300 | 是 |
| CEDRUSALPHA-160f | 40 | 40 | 80 | 80 | 19420 | 19420 | 是 |
| CEDRUSALPHA-256s | 64 | 64 | 128 | 128 | 25568 | 25568 | 是 |
| CEDRUSALPHA-256f | 64 | 64 | 128 | 128 | 43296 | 43296 | 是 |
| CEDRUSALPHA-384s | 96 | 96 | 192 | 192 | 60672 | 60672 | 是 |
| CEDRUSALPHA-384f | 96 | 96 | 192 | 192 | 76176 | 76176 | 是 |
| CEDRUSALPHA-512s | 128 | 128 | 256 | 256 | 98048 | 98048 | 是 |
| CEDRUSALPHA-512f | 128 | 128 | 256 | 256 | 127488 | 127488 | 是 |

八个实例均精确复现 `n + k(a+1)n + (h + d·len)n`；`pk = 2n`、`sk = 4n`。

## 伪代码

### KeyGen（算法 19）
```
keyGen(SK.seed, SK.prf, PK.seed):            # each n bytes, from a RBG of >= 8n bits
  ADRS <- toByte(0,32); ADRS.setLayerAddress(d-1)
  PK.root <- xmssNode(SK.seed, 0, h_{d-1}, PK.seed, ADRS)     # Alg. 8, top tree root
  return SK = (SK.seed, SK.prf, PK.seed, PK.root),  PK = (PK.seed, PK.root)
```

### Sign（算法 20；子算法 4-6、11、13-17）
```
sign(msg, SK, addrnd):
  optRand <- addrnd            # hedged (default); optRand <- PK.seed => deterministic
  R       <- PRF_MSG(SK.prf, optRand, msg)                                    # n bytes
  digest  <- H_MSG(R, PK.seed, PK.root, msg)                                  # m bytes
  md      <- digest[0 : ceil(k(a+log2 w')/8)]
  idxTree <- toInt(next ceil((h-h0)/8) bytes) mod 2^(h-h0)
  idxLeaf <- toInt(next ceil(h0/8) bytes)     mod 2^h0
  ADRS <- 0; ADRS.setTreeAddress(idxTree); ADRS.setType(FTS_TREE)
  ADRS.setKeyPairAddress(idxLeaf)
  sig_FORC <- signFORC(md, SK.seed, PK.seed, ADRS)                            # Alg. 17
  pk_FORC  <- pkFromSigFORC(sig_FORC, md, PK.seed, ADRS)                      # Alg. 18
  sig_HT   <- signHT(pk_FORC, SK.seed, PK.seed, idxTree, idxLeaf)             # Alg. 11
  return  R || sig_FORC || sig_HT

signFORC(md, ...):                                                          # Alg. 17
  (indices, lengths) <- msgToIndices(md, a, log2 w', k)       # LSB-first, Alg. 16
  for i in 0..k-1:
      idx <- i*2^a + indices[i]
      sk  <- PRF(PK.seed, SK.seed, ADRS{FTS_PRF, chain=idx, hash=0})          # Alg. 13
      out || chainFORC(sk, 0, lengths[i], PK.seed, ADRS{FTS_CHAIN, chain=idx})# Alg. 14
      out || Auth[0..a-1]  where Auth[j] = nodeFORC(SK.seed, i*2^(a-j) + (idx_i>>j)^1, j, ...)
  # nodeFORC leaf (Alg. 15): chainFORC(skGenFORC(..), 0, w', ..)  -- w' F-steps

signHT(M, ..):                                                              # Alg. 11
  for layer j = 0..d-1:
      sig_XMSS <- SignXMSS(M, SK.seed, idxLeaf, PK.seed, ADRS{layer=j, tree=idxTree})
      #   = SignOTS(M,..) || Auth[0..h_j-1],  Auth[t] = xmssNode(SK.seed,(idxLeaf>>t)^1,t,..)
      M <- pkFromSigXMSS(idxLeaf, sig_XMSS, M, ..)      # root of this layer's XMSS tree
      idxLeaf <- idxTree mod 2^{h_{j+1}};  idxTree <- idxTree >> h_{j+1}

SignOTS(M, ..):                                                              # Alg. 6
  cs <- floor( (sum_j (w_j - 1)) / 2 )
  (s_0..s_{len-1}) <- rho_w^cs(Int(M))       # Alg. 3: constant-sum encoding, sum s_j = cs
  for i in 0..len-1:
      sk_i   <- PRF(PK.seed, SK.seed, ADRS{OTS_PRF, chain=i, hash=0})
      sig[i] <- chain(sk_i, 0, s_i, PK.seed, ADRS{OTS_HASH, chain=i})   # s_i F-steps
```

### Verify（算法 21、7、10、12、18）
```
verify(msg, SIG, PK):
  if |SIG| != n + k(a+1)n + d*len*n + h*n:  return false      # exact-length check
  (R, SIG_FORC, SIG_HT) <- parse(SIG)
  digest <- H_MSG(R, PK.seed, PK.root, msg); split as in sign -> md, idxTree, idxLeaf
  pk_FORC <- pkFromSigFORC(SIG_FORC, md, PK.seed, ADRS)          # Alg. 18
      # per tree: advance chain node by w'-lengths[i] F-steps, climb a Merkle levels,
      # then pk_FORC <- T_k(PK.seed, ADRS{FTS_ROOT}, root[0..k-1])
  return verifyHT(pk_FORC, SIG_HT, PK.seed, idxTree, idxLeaf, PK.root)   # Alg. 12
      # d x pkFromSigXMSS: pkFromSigOTS advances chain i by (w_i - 1 - s_i) steps,
      # compresses with T_len, then folds AUTH up h_j levels; compare top to PK.root.
```

### 签名布局（算法 20 第 16 行 / 算法 21 第 1 行）
```
sig = R (n) || [ FORC node_i (n) || AUTH_i (a*n) ]_{i<k} || [ OTS_j (len*n) || AUTH_j (h_j*n) ]_{j<d}
```

### 哈希（§1.3，表 1.2/1.3）
```
n <= 32 (160,256):  PRF_MSG = Trunc_n(SM3(SK.prf || optRand || M))
                    PRF/F/H/T_l = Trunc_n(SM3(PK.seed || toByte(0,64-n) || ADRS_c || X))
n >  32 (384,512):  all of PRF_MSG, PRF, F, H, T_l = XOF_SM3(PK.seed || ADRS || X, 8n)
both:               H_MSG = XOF_SM3(R || PK.seed || PK.root || M || ctr, 8m)
ADRS: 32 bytes = layerAddr(4) || treeAddr(12) || addrType(4) || 12 type-specific bytes;
      8 types (OTS_HASH/OTS_PK/XMSS_TREE/FTS_TREE/FTS_ROOT/OTS_PRF/FTS_PRF/FTS_CHAIN).
      ADRS_c is a 22-byte compressed form (1-byte layer, 8-byte tree, 1-byte type).
```

## 实现与规范对照

已检查：深入检查 `src/CEDRUSALPHA-{160s,256f,512s}`，其余五个仅通过 `params/params-cedrusa-sm3-*.h` 检查。文件对应：`sign.c` = 算法 19/20/21，`wots.c`+`wotsx1.c` = 算法 3–7，`merkle.c`+`utilsx1.c` = 算法 8–12，`fors.c` = 算法 13–18，`hash_sm3.c` = PRF/PRF_MSG/H_MSG，`thash_sm3_simple.c` = F/H/T_l，`address.c` = §1.5。未构建或执行任何代码。

一致项。抽查的全部常量与表 1.1 完全一致：160s `SPX_N 20,
SPX_FULL_HEIGHT 68, SPX_D 9, SPX_FORS_HEIGHT 10, SPX_FORS_TREES 16, SPX_FORS_W 8,
SPX_WOTS_LEN 30`、`SPX_WOTS_W_ARRAY = {49,49,48×28}`；256f `{32,65,14,8,45,2,63}`、`[18]⁶³`；512s `{64,65,8,13,47,4,101}`、`[36]⁴⁹×[35]⁵²`。三个实例缓存的 `SPX_WOTS_S` 均等于 `⌊Σ(w_j−1)/2⌋`（706、535、1741）。`message_to_indices`（`fors.c:64-83`）逐位符合算法 16（低位优先，先 `a` 位再 `log₂w′` 位）。`hash_message`（`hash_sm3.c:77-121`）按算法 20 第 5–9 行完全相同的字节宽度与模数拆分摘要。`crypto_sign_verify` 拒绝任何 `siglen != SPX_BYTES`（`sign.c:183`），故无尾随字节可塑性（符合 `security_findings.md` 的 `signature-encoding-malleability: not_found` 条目）。FORC 叶链运行 `w′` 步，签名者在 `lengths[i]` 处停止（`fors.c:31-35,127`），符合算法 14/15/17。

发现的差异：

1. **(a) 真实偏离，仅影响 160s/160f：WOTSα 消息从 20 字节截断为 16 字节。** `chain_lengths()`（`wots.c:154-166`）以 `for (i = 0; i < SPX_N/8; i++) m[i] = bytes_to_ull(msg+i*8, 8)` 构造大整数。对 `n = 20`，`SPX_N/8 == 2`，故只有 `msg[0..15]` 进入 `Int(M)`，`msg[16..19]` 被静默丢弃。算法 6 第 5 行 / 算法 7 第 5 行要求对整个 n 字节元素计算 `Int(M)`。签名与验证一致，故 KAT 通过，但一次性签名实际仅认证 FORC 公钥 / 下层 XMSS 根的 160 位中的 128 位，似乎会使 CEDRUSα-160 的伪造成本远低于声称的 160 位。`n = 32/48/64` 均为 8 的整数倍，不受影响。已在 `report.md` 记录为 sign-04-1。

2. **(a) 真实偏离：PRF 缺少 PK.seed，且没有块对齐填充。** 两张表均定义 `PRF(PK.seed, SK.seed, ADRS)`，将 `PK.seed` 放在最前；`prf_addr()`（`hash_sm3.c:22-39`）计算 `SM3(SK.seed ‖ ADRS)`，完全没有 `PK.seed`。另外，§1.11 与表 1.2 为 SM3（n ≤ 32）实例指定 `PK.seed ‖ toByte(0,64−n) ‖ ADRS_c`，采用 22 字节压缩地址；代码（`thash_sm3_simple.c:13-30`、`hash_sm3.c:22-39`）使用完整 32 字节 `ADRS`，没有零填充，即所有实例均按表 1.3 构建。因此，文档所述 Merkle–Damgård 状态复用优化没有实现，表 1.2 的定义也无法复现交付 KAT。

3. **(b) 规范歧义 / 内部不一致：不存在的计数器。** 图 1.14 显示 `SIG_FORS+C` 为 `4 + k(a+1)n` 字节，`SIG_HT` 为 `4d + (h + d·len)n` 字节，算法 20 第 16 行输出 `R ‖ ctr_FTS ‖ σ_FORC ‖ σ_HT`，但算法 20 从未计算 `ctr_FTS`，算法 21 第 1 行则*不计*计数器字节地检查长度。§1.3 与表 1.2/1.3 中 `H_MSG` 同样接收 `ctr ∈ B^{n_ctr}` 参数，但算法 20 第 4 行未传入。实现没有计数器（`sign.c:116-160`），实测大小也证实无计数器公式，因此这是计数器（“+C”）同族提交的残留文本。

4. **(b) 规范缺漏：逐层高度 `h_i` 未定义。** §1.4 引入 `h = (h₀,…,h_{d−1})`，所有算法都索引该向量，但没有表给出取值，且部分参数集满足 `d ∤ h`（例如 160s：68/9）。实现的划分（160s 为 5×8 + 4×7）是规范未说明的选择；用于 `idxLeaf` 位宽的 `SPX_BOTTOM_TREE_HEIGHT` 与该选择一致。

5. **(c) 有意且等价的重新标记：链索引反转。** `encode()` 写入 `out[l-1-i]`，`gen_chain`/`wots_pk_from_sig` 使用 `wots_w[SPX_WOTS_LEN-1-i]`（`wots.c:98,178,183`），因此链 `i` 使用 `w_{len-1-i}` 而非规范的 `w_i`。签名与验证一致，每条链的地址 `chainAddr` 仍唯一，故这是重新标记而非缺陷，但 §1.5（图 1.2）规定的 `ADRS.chainAddr ↔ w_j` 对应被反转。类似地，`bytes_to_ull` 将消息*最前*的 8 字节填入 `m[0]`（*低*字），所以相对于式 (1.1)，`Int(M)` 的字顺序反转；仍然自洽。

根据八个 `params.h` 文件重新计算：160f、160s、256f、256s、384f、384s、512f、512s 的 `log2 |C_cs(∏[w_j])|` 分别为 160.027、160.028、256.012、256.004、384.030、384.012、512.013、512.036，因此所有参数集均满足 `|C_cs(∏[w_j])| ≥ 2^{8n}`。`encode` 的 `dp` 表（`wots.c:111-126`）存储于 `⌊n/8⌋` 个 64 位字中，所有参数集均发生回绕；使用回绕表的 `encode` Python 模型，对每个参数集抽样 2,002 个输入，未发现编码失败或碰撞。

未验证：未审阅第 3 章的安全归约及具体安全性论证；阅读了 `treehashx1` 的认证路径构造与 `address.c` 的字段打包，但没有逐一对照全部地址图追踪，例外是 `set_chain_addr`（`address.c:79-82`）仅存储链索引低字节，而 `fors.c:52,122,182` 传入最大 `k·2^a − 1` 的值（sign-04-2）；160f、256s、384s、384f、512f 仅检查了 `params.h`。发现 1 的定量安全性影响来自代码解读，而非已实施的攻击。
