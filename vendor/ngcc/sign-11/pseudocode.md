# sign-11 FlexTree：算法概要

[English](pseudocode-en.md)

FlexTree 是 SPHINCS+/SLH-DSA 家族的无状态哈希签名：安全性仅依赖底层哈希（此处为 SM3 及 SM3 派生 XOF）的（第二）原像 / 碰撞抗性，没有结构化代数假设。构造采用随机化哈希后签名：消息摘要在*超树*中选择一个 PORS+FP 有限次密钥，用该密钥签署摘要，再由 d 层 XMSS 树链认证所得 PORS+FP 公钥，XMSS 叶节点为非均匀 WOTS^C 一次性密钥。FlexTree 在三处推广 SLH-DSA：XMSS 树**每层高度可不同**，WOTS^C 链**每条链的长度 w_i 可不同**，FORS 有限次方案替换为 **PORS+FP**（通过 PRNG 得到随机子集，并“强制剪枝”，即通过计数器搜索将认证节点数限制为 m_MAX）。

规范：`sign-11-spec.pdf`（66 页，英文），第 1 章 §1.1–§1.12。实现：`Implementations/Reference_Implementation/Flextree-{160,256,384,512}{f,s}`。

## 参数

规范表 1.3（§1.12）。`h_i` 通过派生得到：`h_0..h_{(h mod d)-1} = ceil(h/d)`，其余为 `floor(h/d)`（§1.2；规范将分界索引写作“k”，属于笔误，`k` 是 PORS 参数）。`h_PORS = ceil(log2 t)`、`s = t - 2^(h_PORS - 1)`，摘要长度为 `m = ceil((h-h_0)/8) + ceil(h_0/8) + n`。

| 参数 | 160s | 160f | 256s | 256f | 384s | 384f | 512s | 512f | 含义 |
|---|---|---|---|---|---|---|---|---|---|
| n | 20 | 20 | 32 | 32 | 48 | 48 | 64 | 64 | 节点/哈希大小，字节 |
| h | 67 | 67 | 67 | 68 | 67 | 64 | 66 | 66 | 超树总高度 |
| d | 9 | 17 | 10 | 17 | 8 | 12 | 8 | 11 | XMSS 层数 |
| t | 42429 | 4721 | 81271 | 16900 | 250491 | 71828 | 429271 | 181922 | PORS 树叶数 |
| k | 15 | 27 | 25 | 35 | 35 | 53 | 48 | 57 | 公开的 PORS 叶数 |
| m_MAX | 160 | 155 | 280 | 270 | 398 | 486 | 560 | 586 | PORS 认证节点上限 |
| w | [32]×[64]^25 | [8]×[16]^39 | [64]^42 | [8]×[16]^63 | [16]^94 | [16]^3×[32]^74 | [32]^101 | [16]×[32]^101 | 逐链 Winternitz 参数 |
| z_b | 5 | 1 | 4 | 1 | 8 | 2 | 7 | 3 | 强制前导零位数 |
| len | 26 | 40 | 42 | 64 | 94 | 77 | 101 | 102 | WOTS^C 链数 |
| n_ctr^OTS, n_ctr^FTS | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 计数器大小，字节 |
| 声称的安全性 | 160 | 160 | 256 | 256 | 384 | 384 | 512 | 512 | 经典位数（量子 = 一半） |

大小（字节）：规范（表 1.3）与已构建参考库的对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Flextree-160s | 40 | 40 | 80 | 80 | 9580 | 9580 | 是 |
| Flextree-160f | 40 | 40 | 80 | 80 | 18672 | 18672 | 是 |
| Flextree-256s | 64 | 64 | 128 | 128 | 25420 | 25420 | 是 |
| Flextree-256f | 64 | 64 | 128 | 128 | 46856 | 46856 | 是 |
| Flextree-384s | 96 | 96 | 192 | 192 | 60180 | 60180 | 是 |
| Flextree-384f | 96 | 96 | 192 | 192 | 73396 | 73396 | 是 |
| Flextree-512s | 128 | 128 | 256 | 256 | 94948 | 94948 | 是 |
| Flextree-512f | 128 | 128 | 256 | 256 | 117296 | 117296 | 是 |

`pk = 2n`、`sk = 4n`（§1.11.1）。规范自身的大小公式为算法 24 第 1 行：`|SIG| = n + n_ctr^FTS + k·n + m_MAX·n + d·(n_ctr^OTS + len·n) + h·n`。根据表 1.3 求值，精确复现**全部八个**实测大小。

## 伪代码

### KeyGen：算法 22，`keyGen_SLH(SK.seed, SK.prf, PK.seed)`
```
ADRS <- toByte(0, 32)
ADRS.setLayerAddress(d-1)
PK.root <- xmssNode(SK.seed, 0, h_{d-1}, PK.seed, ADRS)     // Alg 11
return SK = (SK.seed, SK.prf, PK.seed, PK.root),  PK = (PK.seed, PK.root)
// SK.seed, SK.prf, PK.seed each n bytes from an RBG of >= 8n bits strength.
```

### Sign：算法 23，`signInternal_SLH(msg, SK, addrnd)`
```
ADRS    <- toByte(0, 32)
optRand <- addrnd                        // hedged; deterministic variant uses PK.seed
R       <- PRF_MSG(SK.prf, optRand, msg)
digest  <- H_MSG(R, PK.seed, PK.root, msg)              // m bytes
idxTree <- toInt(digest[0 : ceil((h-h0)/8)])            mod 2^(h-h0)
idxLeaf <- toInt(digest[ceil((h-h0)/8) : +ceil(h0/8)])  mod 2^h0
md      <- digest[ceil((h-h0)/8)+ceil(h0/8) : + n]
ADRS.setTreeAddress(idxTree); ADRS.setTypeAndClear(FTS_TREE)
ADRS.setKeyPairAddress(idxLeaf)
sigma_PORS <- signFTS(md, SK.seed, PK.seed, ADRS, R)          // Alg 19
pk_PORS    <- pkFromSigPORS(sigma_PORS, md, PK.seed, ADRS, R) // Alg 20
sigma_HT   <- signHT(pk_PORS, SK.seed, PK.seed, idxTree, idxLeaf)  // Alg 14
return R || sigma_PORS || sigma_HT                       // Figure 1.16
```
实际使用的子算法（规范编号）：
```
Alg 19 signFTS:   ctr <- -1
                  repeat ctr <- ctr+1
                         I <- rho_{[t] choose k}( H_PORS(R, ctr, md) mod C(t,k) )
                         A <- octopus(I)                 // Alg 18: minimal auth set
                  until |A| <= m_MAX                     // "forced pruning"
                  return ctr || {skGenPORS(.., i)}_{i in I} || {nodePORS(.., A[j])}_j
Alg  3/5/6 rho:   bijection [C(t,k)] -> k-subsets of [t], combinatorial-number system;
                  Alg 5/6 are the binomial-lower-bound form the code implements.
Alg 17 nodePORS:  PORS tree is NOT perfect: s = t - 2^(h_PORS-1); 2s leaves at height 0,
                  2^(h_PORS-1)-s leaves at height 1.
Alg 14 signHT:    sigma_XMSS <- SignXMSS(M, ..., idxLeaf, layer 0);  then for j = 1..d-1:
                  idxLeaf <- idxTree mod 2^h_j; idxTree <- idxTree >> h_j;
                  root <- pkFromSigXMSS(...); sign root at layer j; concatenate.
Alg 12 SignXMSS:  Auth[j] <- xmssNode(SK.seed, floor(idx/2^j) XOR 1, j, ...) for j<h_i;
                  sigma_OTS <- SignOTS(M, ...);  return sigma_OTS || Auth.
Alg  9 SignOTS:   digest <- H_Root(PK.seed, rootHashAddr, M); increment an internal counter
                  until leadingBits(digest, z_b) = 0^z_b AND
                        IntSeq_w(trailingBits(digest, 8n - z_b)) lies on the constant-sum
                        shell C_cs( prod_j [w_j] ),  cs = floor( sum_j (w_j - 1) / 2 );
                  emit ctr (4 B) then chain(sk_i, 0, s_i, ..) for i < len  (Fig. 1.12).
                  -> checksum-free "WOTS^C": no separate checksum chains.
Alg  7 chain:     tmp <- F(PK.seed, ADRS.setHashAddress(j), tmp), j = i .. i+s-1.
```

### Verify：算法 24，`verifyInternal_SLH(msg, SIG, PK)`
```
if |SIG| != n + n_ctr^FTS + k*n + m_MAX*n + d*(n_ctr^OTS + len*n) + h*n: return false
R <- SIG.getR();  SIG_PORS <- SIG.getSIG_PORS();  ctr_FTS <- SIG_PORS.getCounterFTS()
if ctr_FTS not valid: return false
digest  <- H_MSG(R, PK.seed, PK.root, msg)
idxTree, idxLeaf, md  <- split digest exactly as in Alg 23 lines 5-9
ADRS.setTreeAddress(idxTree); ADRS.setTypeAndClear(PORS_TREE)   // = FTS_TREE
ADRS.setKeyPairAddress(idxLeaf)
pk_PORS <- pkFromSigPORS(SIG_PORS, md, PK.seed, ADRS, R)        // Alg 20 -> Alg 21
return verifyHT(pk_PORS, SIG_HT, PK.seed, idxTree, idxLeaf, PK.root)  // Alg 15
```
`Alg 21 computeRoot` 从 k 个公开叶及章鱼式认证节点重构 PORS 根，逐层合并兄弟节点对，仅在折叠第 0 层之后插入高度为 1 的叶（索引 `>= 2s`）。

### 哈希实例化（表 1.4、1.5，§1.12）：全部基于 SM3
```
FlexTree-160 / -256  (Table 1.4)          FlexTree-384 / -512 (Table 1.5)
 PRF_MSG  Trunc_n(SM3(SK.prf||optRand||M))   XOF_SM3(SK.prf||optRand||M, 8n)
 H_MSG    XOF_SM3(R||PK.seed||PK.root||M, 8m)         (same)
 H_PORS   XOF_SM3(SM3(R||md||0^(64-2n)||ctr), 8(n+ceil(log2 C(t,k)/8)))
                                              XOF_SM3(R||md||ctr, 8(n+...))
 F,H,T_len,H_Root,PRF
          Trunc_n(SM3(PK.seed || 0^(64-n) || ADRS_c || M))
                                              XOF_SM3(PK.seed || ADRS || M, 8n)
```
`ADRS_c` 为 22 字节压缩地址（1 字节 layerAddr、8 字节 treeAddr、1 字节 addrType 等）；`0^(64-n)` 填充使首个 64 字节块后的 SM3 Merkle-Damgard 状态能跨调用缓存。规范（§1.12）明确*警告* SM3/XOF_SM3 按理想原语建模，“这些实例的实际安全强度可能达不到规定安全等级”。

## 实现与规范对照

**检查范围。** `sign.c`（算法 22/23/24）、`merkle.c`+`wots.c`/`wotsx1.c`（算法 7-15）、`pors_fp.c`（算法 16-21，另通过 `params/pors_precomputed-flextree-*.h` 中约 9.8 MB 的预计算二项式表实现算法 3/5/6）、`hash_sm3.c` 与 `thash_sm3_simple.c`（表 1.4/1.5）、`params/params-flextree-*.h`（表 1.3）。未构建或执行。

**一致项。**
- 参数抽查：8 个常量 x 8 个实例，均来自 `params/params-flextree-*.h`（`SPX_N`、`SPX_FULL_HEIGHT`、`SPX_D`、`SPX_PORS_FP_T`、`SPX_PORS_FP_K`、`SPX_PORS_FP_MAX_AUTH_NODES`、`SPX_WOTS_LEN`、`WOTS_ZERO_BITS`）：**全部值符合表 1.3**（n、h、d、t、k、m_MAX、len、z_b）。将 160f/160s/256f/512f 的 `SPX_WOTS_W_ARRAY` 与 `w` 列核对，一致，包括较短的首条链。
- `SPX_BYTES`（`params-flextree-*.h`）为 `n + (4 + (k+m_MAX)n) + d*len*n + h*n + 4d`，在代数上与算法 24 第 1 行相同，八个实测大小均符合表 1.3。
- 可变树高：`sign.c:143-150`（签名）及 `sign.c:220-227`（验证）构造 `merkle_tree_heights[]`，在**底层**安排 `num_k = h - floor(h/d)*d` 棵高度 `floor(h/d)+1` 的树，符合 §1.2 的 `h_0 = ceil(h/d)`。
- 摘要拆分：`hash_sm3.c` 的 `SPX_DGST_BYTES = n + ceil((h-h0)/8) + ceil(h0/8)`，精确等于规范 `m`；`SPX_BOTTOM_TREE_HEIGHT` 就是叶索引字段所用 `h_0`。
- `H_PORS` 输出长度为 `n + PORS_TOTAL_COMBINATION_BYTES = n + ceil(log2 C(t,k)/8)`（`gen_pors_precomputed.py:144`），符合式 (1.6)；按算法 19 第 5 行，在 rho 解码前将结果模 `C(t,k)` 归约（`pors_fp.c:202-217`）。
- PORS 地址类型：实现复用 SPHINCS+ 名称 `SPX_ADDR_TYPE_FORSTREE`/`FORSPRF`（`pors_fp.c:447-455`），对应规范的 `FTS_TREE`。签名与验证一致，仅名称不同。

**差异 (a)：真实偏离，仅影响 FlexTree-160*、-256*。** `thash_sm3_simple.c:13-31` 计算 `Trunc_n(SM3(PK.seed || ADRS[32] || M))`，`hash_sm3.c:18-38` 计算 `PRF = Trunc_n(SM3(PK.seed || ADRS[32] || SK.seed))`。表 1.4 指定 `Trunc_n(SM3(PK.seed || toByte(0, 64-n) || ADRS_c || M))`，即 64 字节 PK.seed 填充及 **22 字节压缩** `ADRS_c`。实现两者均未使用：采用完整 32 字节地址，不填充。八个实例目录均提供*相同*的 `thash_sm3_simple.c`（通过 `diff` 验证逐字节一致），因此这是按表 1.5 编写的一条代码路径，也应用于表 1.4 实例。后果：(i) 遵循表 1.4 的独立实现无法与 160s/160f/256s/256f 的 KAT 互操作；(ii) 所述填充性能理由（“复用一次单块计算后的中间状态”，§1.12）未实现，`initialize_hash_function()`（`hash_sm3.c:13-16`）为空桩函数。未见明显安全性损失（完整地址包含 `ADRS_c` 的全部信息），但规范/代码不一致。

**差异 (b)：规范歧义，影响全部实例。** `H_PORS` 参数顺序：算法 19 第 5 行写 `H_PORS(R, ctr, md)`，表 1.4/1.5 则定义为 `H_PORS(R, md, ctr)`，对应字节串 `R || md || ... || ctr`。`pors_fp.c:219-237` 按算法 19 哈希 `R || ctr || md`。另外，n <= 32 时代码直接调用 `pseudoXOF`，而非表 1.4 中由 `XOF_SM3` 包装的内部 `SM3(R || md || 0^(64-2n) || ctr)`；这与 (a) 一样将表 1.4 合并为表 1.5 路径。

**未验证。** `rho`/`LowerBound` 对应（算法 3/4/5/6）仅检查接口层面，约 9.8 MB 机器生成二项式表未重算，`gen_pors_precomputed.py` 未附摘要清单（已在 `security_findings.md` 的“优先实验”中注明）。

**恒定和差异（已验证）。** 算法 9 明确使用 `floor(sum_j(w_j-1)/2)`。代码累加互补数字之和并与向下取整的 `WANTED_CHECKSUM` 比较；对 FlexTree-384f、FlexTree-512s，这使被接受的原始数字和为向上取整的 1170、1566，而非规定的向下取整值 1169、1565。规范签名者会终止，但两种定义不能互操作。交叉参考：`security_findings.md` 报告未确立声明违反，并有一项未解释观察（Flextree-160f 签名第 3613 字节的位翻转签名被接受），与上述检查互不相关。
