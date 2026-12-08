# sign-29 Tins：算法概要

[English](pseudocode-en.md)

MPC-in-the-Head 签名：针对 Huth–Joux（2024）的**归一化子域双线性碰撞（NSBC）**问题的 TCitH（脑内阈值计算）零知识证明，在最后一个挑战上加入工作量证明（搜索）项，通过 Fiat–Shamir 实现非交互性。承诺采用 GGM 种子树上的批量除一向量承诺（BAVC）；每次重复通过打开 1 次多项式的一个随机求值点检查关系。

规范：`sign-29-spec.pdf`（23 页），§2.2（NSBC）、§4.1（子例程，算法 1–14）、§4.2–4.4（算法 15–17）、§5（表 2）、§7.2（表 5）。

困难性假设（§2.2，定义 1 / §6.1，假设 1）。给定在 F_q 上线性无关的 û = (u, u_{n−2}, u_{n−1}) ∈ F_{q^k}^n 和 v̂ = (v, v_{n−2}, v_{n−1}) ∈ F_{q^k}^n，寻找满足下式的 α, β ∈ F_q^{n−2}：
```
(⟨u,α⟩ + u_{n−2})·(⟨v,β⟩ + v_{n−1}) = (⟨u,β⟩ + u_{n−1})·(⟨v,α⟩ + v_{n−2}).
```
注意*子域*结构：û、v̂ 位于大域 F_{q^k}，但见证 α、β 定义在基础域 F_q = F_2 上。

## 参数（§5，表 2）

| 参数 | Tins-128 | Tins-256 | Tins-512 | 含义 |
|---|---|---|---|---|
| λ | 128 | 256 | 512 | 安全参数 |
| q | 2 | 2 | 2 | 基础域 |
| k | 276 | 528 | 1044 | 扩张次数； |F_{q^k}| 元素 = k 位 ≈ 2λ |
| n | 140 | 268 | 524 | 向量长度；规范要求 n ≈ k/2 |
| µ | 12 | 12 | 12 | 树深度，N = 2^µ |
| N | 2^12 | 2^12 | 2^12 | 每棵 GGM 树叶子数（参与方） |
| τ | 12 | 24 | 47 | 重复次数 |
| Topen | 125 | 255 | 510 | 一次 BAVC 打开中最多公开的节点数 |
| ω | 6 | 4 | 6 | 搜索（工作量证明）位数 |
| 声称的安全性 | 137 | 261 | 521 | 经典位数（规范自身声明） |

可靠性目标（§5）：选择 N、τ、ω，使 `(2/N)^τ ≤ 1/2^{λ−ω}`；Topen 设置为约 20% 的打开信息能够容纳。

大小（字节），规范（§7.2 表 5）与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Tins128 | 51 | 51 | 32 | 32 | 3284 | 3284 | 是 |
| Tins256 | 98 | 98 | 64 | 64 | 13012 | 13012 | 是 |
| Tins512 | 195 | 195 | 128 | 128 | 51187 | 51187 | 是 |

私钥恰为两个 λ 位种子（2λ/8 = 32/64/128 字节），因此 sk 仅含种子，与 §4.2 一致。pk = λ + k 位 = ⌈(λ+k)/8⌉ = 51/98/195。§4.3 签名公式 `|σ| = 2λ + 64 + 2λ + (λ·Topen + τ·2λ) + τ(2n − 4 + k)` 位，精确复现全部三个实例的 3284 / 13012 / 51187 字节。

## 伪代码

### KeyGen：算法 15（§4.2）
```
seed_sk <- TRG.Seed(λ)
seed_pk <- TRG.Seed(λ)
(û, v̂, α, β) <- ExpandSecretVector(seed_sk, seed_pk)        // Alg. 3
pk <- (seed_pk, v_{n−1})
sk <- (seed_sk, seed_pk)
```
`ExpandSecretVector`（算法 3）在此*植入* NSBC 实例：
```
(û, v, v_{n−2}) <- ExpandPublicVector(seed_pk)               // Alg. 2: (2n−1)·k F_2-bits
(α, β)          <- SampleFieldElement(seed_sk, 2n−4, offset) // the witness, over F_q
retry (offset += 2n−4) while ⟨u,α⟩ + u_{n−2} = 0
v_{n−1} := [ (⟨u,β⟩+u_{n−1})(⟨v,α⟩+v_{n−2}) − (⟨u,α⟩+u_{n−2})⟨v,β⟩ ] / (⟨u,α⟩+u_{n−2})
retry if û = γ·v̂ for some γ ∈ F_q                            // independence over F_q
```
因此 v_{n−1} 是 pk 中唯一非种子部分，它使 (α, β) 在构造上成为碰撞。

### Sign：算法 16（§4.3）
```
salt  <- TRG.Seed(2λ)
rseed <- TRG.Seed(λ)
(û, v̂, α, β) <- ExpandSecretVector(seed_sk, seed_pk)
(base, δ, h_sh, key, aux) <- CommitPoly(salt, rseed, α, β)     // Alg. 9: BAVC.Commit
                                                               // + per-rep sharing of (α,β)
for e = 0 .. τ−1:
    (p_mid[e], p_base[e]) <- ComputePoly(base[e], δ[e], α, β, û, v̂)   // Alg. 10
h_piop <- Hash2( seed_pk, salt, msg, h_sh,
                 p_mid[0..τ−1], p_base[0..τ−1], v_{n−1} )
(ctr, π_BAVC) <- OpenRandomEva(key, h_piop)                    // Alg. 12: grind on ctr
                    // derive the challenge points and v_grinding from
                    // PRG(h_piop || bin64(ctr), τ·µ + ω)  (Alg. 11),
                    // require ω zero grinding bits, open all-but-one per tree,
                    // restart if the opening needs more than Topen nodes
σ := (salt, ctr, h_piop, π_BAVC, p_mid, aux)
```

### Verify：算法 17（§4.4）
```
parse pk = (seed_pk, v_{n−1});  σ = (salt, ctr, h_piop, π_BAVC, p_mid, aux)
(û, v, v_{n−2}) <- ExpandPublicVector(seed_pk);   v̂ := (v, v_{n−2}, v_{n−1})
(eval, point, h_sh, v_grinding) <- ComputeEva(salt, ctr, h_piop, π_BAVC, aux)  // Alg. 13
                    // re-derives the challenge points from PRG(h_piop || bin64(ctr)),
                    // rebuilds the N−1 opened leaves, checks the ω grinding bits
for e = 0 .. τ−1:
    p_base[e] <- RecomputePolyProof(point[e], eval[e], û, v̂, p_mid[e])  // Alg. 14
h'_piop <- Hash2( seed_pk, salt, msg, h_sh,
                  p_mid[0..τ−1], p_base[0..τ−1], v_{n−1} )
return (h'_piop == h_piop)
```
（以上顺序属于*签名端*；见偏差 2，规范算法 17 第 6 行印出了不同且不兼容的顺序。）

### 哈希 / 域分隔（§4.1.1）
```
Hash_i : {0,1}* -> {0,1}^{2λ},  Hash_i(data) := Hash( i , data ),  i ∈ {1,2,3}
   with the prefix i encoded in ONE byte.
PRG(seed, klen), TRG.Seed(λ): left abstract by the spec ("black box").
Encrypt-λ(key, msg): a λ-bit block cipher, "selection depends on the security level".
```

## 实现与规范对照

已检查内容。Makefile 从 `ff_arith.c SIG_TINS<level>.c drng.c bavc_commit.c auxfunc.c` 构建 `Implementations/Reference_Implementation/Tins{128,256,512}`。已阅读 `src/Tins128/params.h`（全部三个等级）、`src/Tins128/SIG_TINS128.c` 中完整 `sig_sign` 和 `sig_verify`，以及 `SIG_TINS256.c` 和 `SIG_TINS512.c` 对应区域。

一致项。
- 参数抽查：从 `src/Tins<L>/params.h` 检查全部三个等级的八个方案常量：`LAMBDA` 128/256/512、`N 4096`（= 2^µ，`MU 12`）、`K` 276/528/1044、`N_TUPLE` 140/268/524（= n）、`TAU` 12/24/47、`T_OPEN` 125/255/510、`Omega` 6/4/6。全部与表 2 一致。
- `PK_SIZE = PK_SEEDLEN + FE_BYTES` = λ/8 + ⌈k/8⌉ 和 `SK_SIZE = SK_SEEDLEN + PK_SEEDLEN` = 2λ/8 精确复现表 5，且与 §4.2 的 pk = (seed_pk, v_{n−1})、sk = 两个种子一致。
- `SIG_SIZE`（`params.h:34`）= `SALT_SIZE + sizeof(long long) + COMMIT_SIZE +
  NODE_SIZE·T_OPEN + COMMIT_SIZE·TAU + (K·TAU + (N_TUPLE−2)·TAU·2 + 7)/8`，逐项对应 §4.3 公式（2λ 盐、64 位 ctr、2λ h_piop、π_BAVC 的 λ·Topen + τ·2λ、p_mid ‖ aux 的 τ(k + 2(n−2))），得到 3284/13012/51187。
- 域分隔按规范实现：签名端（`SIG_TINS128.c:279`）和验证端（`:419`）均在 Hash2 吸收前设置 `nonce[0] = 2`。
- 各等级哈希实例化不同：Tins128 使用 `sm3hash(256, ...)`（SM3，2λ = 256 位输出）；Tins256/Tins512 使用 `pseudohash(2λ, ...)`。两者均符合 §4.1.1 接口 `{0,1}* -> {0,1}^{2λ}`；规范有意不固定具体原语，因此属于 (c)，非偏差。

**偏差 1（实际偏差，仅 Tins128，与安全性相关）：验证端对未初始化内存进行比较，并破坏了本应比较的值。** 在 `src/Tins128/SIG_TINS128.c` 中：
```
363:  memcpy(h_piop, sn + pos, sizeof(hash_t));   // parse h_piop OUT OF THE SIGNATURE
414:  hash_t test_h_piop;                          // declared, never written
430:  sm3hash(256, nonce, ..., h_piop);            // RECOMPUTED hash overwrites the parsed one
436:  ch = ch | (h_piop[i] ^ test_h_piop[i]);      // compares recomputed vs UNINITIALIZED
439:  return !(ch == 0);
```
签名提供的 `h_piop` 在第 430 行被覆盖，第 436 行比较读取 32 字节未初始化栈内存。这是未定义行为，意味着 Tins128 **完全未执行**算法 17 第 7 行的最终 Fiat–Shamir 相等检查。`Tins256`（`SIG_TINS256.c:430`）和 `Tins512`（`SIG_TINS512.c:439`）相同位置将重算摘要写入 `test_h_piop`，是正确的，确认 128 位文件第 430 行是转写失误而非有意设计。分类：(a) 实际偏差。它可能是 `security_findings.md` 中 Tins128 的 `sig-signature-flip` 问题根因（“抽样位 843 修改签名后被接受”）；Tins256/Tins512 的对应问题须有其他原因，无法由此解释。

**偏差 2（规范缺陷）：算法 16 和 17 对不同记录求哈希。** 算法 16 第 8 行吸收 `(seed_pk, salt, msg, h_sh, p_mid[0..τ−1], p_base[0..τ−1], v_{n−1})`，算法 17 第 6 行吸收 `(seed_pk, v_{n−1}, salt, msg, h_sh, p_mid[0], p_base[0], …, p_mid[τ−1],
p_base[τ−1])`，即 v_{n−1} 移至前方，p_mid/p_base 从拼接改为交错。按印出文本，诚实签名永远无法验证。实现两端都采用签名端顺序（`SIG_TINS128.c:279-288` 对 `:419-430`：标签 ‖ seed_pk ‖ salt ‖ msg ‖ h_sh ‖ 全部 p_mid ‖ 全部 p_base ‖ v_{n−1}），因此算法 16 是正确解读。分类：(b) 规范错误，不影响实现。

**偏差 3（实际偏差，全部三个等级）：未绑定签名长度。** `sig_verify` 从调用方声明长度算术推导 BAVC 路径长度（`SIG_TINS128.c:354-356`）：`path_size = (sn_len_bytes − NTemp) / NODE_SIZE`，其中 `NODE_SIZE = λ/8` = 16/32/64。整数除法使短于 NODE_SIZE 字节的追加尾部被静默忽略，从不进入哈希，因此扩展签名仍原样通过验证。这是全部三个实例 `sig-append` 问题（“追加字节的签名被接受”）的根因。规范 §4.3 将公式称为*最大*大小（“Tins 签名 σ 的最大位大小为……”），即有意采用可变长度签名，但 §4.3 和 §4.4 均未规定验证端如何恢复 Topen/path_size，也未要求拒绝非规范长度。分类：(a) 实现缺陷，叠加 (b) 规范缺口。

**偏差 4（规范缺口）。** §4.1.2 明确将 `TRG.Seed` 和 `PRG` 作为黑盒（“实际实现中可依据具体情况实现”），§4.1.1 未规定 `Encrypt-λ`。因此定理 1 的随机预言机/PRG 假设无法与任何指定原语核对。构建通过共用 NGCC `drng_algorithm` 提供随机性（按 Makefile），`security_findings.md` 确认密钥生成消耗该随机源。

**偏差 5（实际偏差，Tins128 和 Tins256）：搜索判定。** `ExpandChallengePoint`（`Tins128/bavc_commit.c:481-508`）用 `h_piop ‖ ctr` 为 DRNG 提供种子，获取 `TAU*MU + Omega` 位，并将 `v_grinding` 设为 `(buffer[last] >> 4) | (buffer[(TAU-1)/2*3+1] << 4)`（`:507`；`Tins256` 的 `:501`，`Tins512` 的 `:523`）。τ 为偶数时，第二字节的低半字节是最后挑战索引的高四位，因此 `v_grinding == 0` 检查四个新鲜位并要求 `i*[τ−1] < 256`，而非算法 11 的 ω 个新鲜位。驱动对 400000 个计数器调用 `ExpandChallengePoint`（gcc 15.2.0，`-O2 -std=c99`），Tins128（ω = 6）约 263 次通过 1 次，Tins256（ω = 4）约 270 次通过 1 次，最后索引从不超过 255；Tins512（τ 为奇数）约 65 次通过 1 次，与 ω = 6 一致。分类：(a) 实际偏差。

未验证。未逐行对照规范检查 `CommitPoly`（算法 9）、`ComputePoly`（算法 10）、`OpenRandomEva`（算法 12）、`ComputeEva`（算法 13）或 `RecomputePolyProof`（算法 14），也未检查 `bavc_commit.c` 的 BAVC 树构造和 `ff_arith.c` 的 F_{2^k} 算术。除偏差 5 驱动外，未运行代码；上述测试结果引用自 `sign-29/security_findings.md`。偏差 1 的*运行时*效果依赖栈内容和编译器选择，未测量；源码缺陷确定，但可观察行为尚未充分刻画。
