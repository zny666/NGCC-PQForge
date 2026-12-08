# sign-06 COMPASS-SIG：算法概要

[English](pseudocode-en.md)

采用 Fiat–Shamir 中止机制的模格签名（源自 Dilithium/ML-DSA），属于“紧凑后量子安全套件”。密钥恢复归约到 `R_q = Z_q[X]/(X^n+1)` 上的 MLWE；伪造归约到 MSIS 及其变体 `SelfTargetMSIS^R`（§3.1，定义 1–3），其中 ML-DSA 的 `t` 被替换为 `Decomp_d(Comp_d(t))`。有两处有意区别于 ML-DSA：**没有提示向量**（公钥中的 t1 保留足够信息，验证者无需提示，从而缩小签名并将 MISIS 范数界减半），以及**额外的欧氏下界检查** `‖δz‖² + ‖w0'‖² ≥ B·γ2²`，设计者称为 Shell-MISIS / Shell-CVP，迫使伪造者在立方体（ℓ∞）与球体（ℓ2）之间的壳中寻找向量。

规范：`sign-06-spec.pdf`（31 页），英文，§2.3（算法 1–3）；参数见 §3.3 表 1，大小见表 2。

## 参数

| 参数 | 128 | 256 | 384 | 512 | 含义 |
|---|---|---|---|---|---|
| q | 2081281 | 2081281 | 8380417 | 8380417 | 模数 |
| n | 256 | 256 | 512 | 512 | 环次数（X^n+1） |
| (k, l) | (3, 4) | (7, 7) | (5, 6) | (7, 7) | MLWE 样本数 / 秘密维度 |
| η_s = η_e | 1 | 1 | 1 | 1 | 秘密/误差 ℓ∞ 界 |
| d | 4 | 5 | 5 | **5（规范）/ 6（实现）** | 公钥压缩位数 |
| γ1 | 2^15 | 2^17 | 2^18 | 2^19 | 掩码 y 的 ℓ∞ 界 |
| γ2 | 130080 | 520320 | 1047552 | 2095104 | 拆分界 = (q−1)/16、/4、/8、/4 |
| δ | 4 | 4 | 4 | 4 | 缩放 ⌊γ2/γ1⌉ |
| τ | 30 | 60 | 78 | 120 | c' 的非零元素数 |
| B | 560 | 1120 | 1760 | 2240 | 欧氏（壳）界 |
| c̃ 字节数 | 32 | 48 | 48 | 64 | 挑战哈希长度（实现 `CTILDEBYTES`） |
| 声称的安全性 | 128 | 256 | 384 | 512 | 经典位数（量子为 80/128/192/256） |

大小（字节）：规范（表 2）与已构建参考库的对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| COMPASS-SIG-128 | 1664 | 1664 | 960 | 960 | 2080 | 2080 | 是 |
| COMPASS-SIG-256 | 3616 | 3616 | 2144 | 2144 | 4080 | 4080 | 是 |
| COMPASS-SIG-384 | 5792 | 5792 | 3136 | 3136 | 7344 | 7344 | 是 |
| COMPASS-SIG-512 | 7648 | 7648 | 4608 | 4608 | 9024 | 9024 | 是 |

八项大小声明均精确复现。注意 512 的公钥大小 7648 仅在 d = 6（32 + 7·512·17/8）时成立，而非表 1 印出的 d = 5；规范表 1 与表 2 相互矛盾，实现遵循表 2。

## 伪代码

### KeyGen（算法 1，§2.3.1）
```
Input: seed <- {0,1}^n
1. (rho, sigma) := G(seed)                       # pk.seed, sk.seed
2. A_hat := ExpandA(rho)          in T_q^{k x l} # NTT domain
3. (s, e) := Sample(S_{eta_s}^l x S_{eta_e}^k, sigma)
4. t := INTT(A_hat o NTT(s)) + e   mod q
5. t1 := Comp_d(t);  t0 := t - Decomp_d(t1)
6. pk := (rho, t1);  sk := (seed, s, e, t0)
```
其中（§2.2.4），x>0 时 `Comp_d(x) = ⌊(x−1)/2^d⌋`，否则为 `⌊x/2^d⌋`，且 `Decomp_d(x) = x·2^d + 2^{d−1}`。

### Sign（算法 2，§2.3.2）
```
Input: pk=(rho,t1), sk=(seed,s,e,t0), message m, random seed rho_r
1. A_hat := ExpandA(rho)
2. mu := H(pk || m)
3. (y, rho_r) := Sample(S~_{gamma1}^l x {0,1}^n, rho_r)   # rho_r is updated
4. w  := INTT(A_hat o NTT(y))      in R_q^k               # only NTT use
5. (w1, w0) := Split(w, gamma2)
6. c := H(mu || w1);  c' := SampleInBall_tau(c)
7. z := y + c'·s;  (u1, u0) := Split(w - c'·e, gamma2)
8. if ‖z‖_inf >= gamma1 - eta_s·tau  or  ‖u0‖_inf >= gamma2 - eta_e·tau: goto 3
11. (w1', w0') := Split(w - c'·e + c'·t0, gamma2)
12. if w1' != u1: goto 3                                  # replaces ML-DSA hints
15. if ‖delta·z‖^2 + ‖w0'‖^2 < B·gamma2^2: goto 3         # shell / Shell-MISIS
Output: sigma = (z, c)
```

### Verify（算法 3，§2.3.3）
```
Input: pk=(rho,t1), m, sigma=(z,c)
1. A_hat := ExpandA(rho)
2. mu := H(pk || m)
3. c' := SampleInBall_tau(c)
   (w1', w0') := Split( INTT(A_hat o NTT(z)) - c'·Decomp_d(t1), gamma2 )
4. if ‖z‖_inf < gamma1 - eta_s·tau
      and ‖delta·z‖^2 + ‖w0'‖^2 >= B·gamma2^2
      and H(mu || w1') = c:            output Pass
   else                                output Fail
```

### 哈希与压缩（§2.2.3–2.2.4）
```
SampleInBall_tau(rho):                    # Fig. 1, inside-out Fisher-Yates
  c := 0^n
  for i := n-tau to n-1:
    j <- {0,...,i} ;  s <- {0,1}          # randomness from XOF(rho)
    c_i := c_j ;  c_j := (-1)^s
  return c                                # tau entries of +-1

Split(x, gamma): p := ⌈q/(2·gamma+1)⌉
                 x1 := ⌊(p/q)·x⌉ mod+ p ;  x0 := x - x1·2·gamma mod± q
ExpandA(rho) -> A_hat in T_q^{k x l} sampled uniformly directly in NTT domain
                (shared convention with COMPASS-KEM)
```
签名编码（实现，“打包”节）：`sig = c̃ (CTILDEBYTES) ||
z[0..l-1]`，每个 z 多项式将 `γ1 − z_i` 精确打包为 `Z_BITS` 位（四个等级为 16/18/19/20，即 `Z_BITS = log2(2γ1)`），逐组字节对齐，**没有空余位，也没有提示向量**；编码在 S̃_γ1 上为双射，不允许自由尾随字节。

## 实现与规范对照

已对照 `Implementations/Reference_Implementation/COMPASS-SIG-{128,256,384,512}/` 检查（Makefile 以 `-DCOMPASS_SIG_MODE=N` 构建的四个目录）。四个实例全部 C 源码与头文件，包括 `params.h`/`rounding.h`，均逐字节相同（md5 验证），因此以下审查覆盖全部四个。文件：`sign.c`（KeyGen / Sign / Verify）、`rounding.c`（Split、power2round）、`poly.c`（SampleInBall、uniform_gamma1、打包）、`polyvec.c`（`polyvec_check_L2_bound`）、`packing.c`、`params.h`。sign-06 没有 `review-o48.md`；`security_findings.md` 报告 KAT 通过 4/4，未复现攻击。

**一致项。** 四个等级的 `params.h` 均精确复现表 1 的 q、n、k、l、η、γ1、τ、B，γ2 为 `(Q-1)/16, /4, /8, /4` = 130080 / 520320 / 1047552 / 2095104（四个等级均抽查 q、n、k、l、γ2、τ、B）。算法 2 的三项拒绝条件按顺序存在于 `sign.c`，包括无需提示的 `w1' != u1` 重新推导。`polyvec_check_L2_bound`（`polyvec.c`）计算 `‖z‖² + ⌈‖w0‖²/16⌉ < B·(γ2/4)²`，在硬编码 δ = 4 下精确对应规范的 `‖δz‖² + ‖w0'‖² < B·γ2²`，验证则应用反向不等式。`y` 由 `polyz_unpack` 解包 XOF 流生成，范围精确为 S̃_γ1 = (−γ1, γ1]。如所述，任何位置都没有提示向量。

**差异。**

1. *（规范内部矛盾，实现遵循大小）* 表 1 为 COMPASS-SIG-512 给出 d = 5；`COMPASS-SIG-512/params.h:99` 设置 `#define D 6`。仅 d = 6 能得到表 2 的 pk = 7648、sk = 4608，与已构建库的报告一致。

2. **(a) 真实偏离，影响等级 384、512。** `poly_challenge`（`COMPASS-SIG-512/poly.c:872,881-883,899-900`）仅将 **64** 个符号位载入单个 `uint64_t signs`，每个非零系数右移一次。τ = 78（等级 384）、τ = 120（等级 512）时，`signs` 在第 64 个系数后耗尽，最后 τ−64 个（分别为 14、56）非零挑战系数确定为 `+1`。规范图 1 步骤 04 要求 τ 个位置各有全新 `s ← {0,1}`。位置索引 `b = buf[pos++]`（`poly.c:895`）也仅为一个字节，故 n = 512 时测试 `b > i` 从不拒绝，位置 256 … n−τ−1 从不为非零。sign-06-5 将所得挑战像大小上界定为 2^335.6（等级 384）、2^454.9（等级 512）。等级 128（τ=30）、256（τ=60）不受影响。

3. **(a) 真实偏离 §2.3.1 所述抗密码窃密属性。** 规范算法 1 第 8 行设置 `sk := (seed, s, e, t0)`，上下文明示存储*主种子*的理由是“使私钥持有者能验证 s、e 正确……避免某些密码窃密攻击”。`pack_sk`（`COMPASS-SIG-128/packing.c:101`）却存储 `rho || key || tr || s || e || t0`（ML-DSA 布局）；主种子从未保留，因此无法从 sk 实现声称的自检。

4. **(c) 等价重定义。** `power2round`（`rounding.c:17`）使用 `t1 = (t + 2^{d−1} − 1) >> d`、`t0 = t − t1·2^d`，验证以 `polyveck_shiftl` = `t1·2^d` 重构（`sign.c`、`polyvec.c:287`），即**没有**规范 `Decomp_d` 的 `+2^{d−1}`。签名与验证一致，且以下界相同：
|t0| ≤ 2^{d−1}，因此这是等价的重新居中；但实现并非 §2.2.4 的字面 `Comp_d`/`Decomp_d` 函数（因而也不同于定义 3 的 `SelfTargetMSIS^R` 定义）。

5. **(b)/(a) 消息绑定采用 ML-DSA，而非规范。** 规范：`µ = H(pk‖m)`。实现（`sign.c`）：`tr = SHAKE256(pk, 64)`，随后 `µ = SHAKE256(tr ‖ 0x00 ‖ ctxlen ‖ ctx ‖ m, 64)`。pk 绑定等价（tr 是 pk 的 CRH），但规范**未记载上下文字符串前缀**。签名随机性同样采用 ML-DSA 的 `ρ' = SHAKE256(key ‖ rnd ‖ µ)` 加 16 位 nonce 计数器，而非规范每轮“更新 ρ”的改写；默认构建还采用**确定性**签名（除非启用 `COMPASS_SIG_RANDOMIZED_SIGNING`，否则 `rnd` 全零），尽管提交归类为随机化。这里 `SHAKE256` 指实现的 `shake256_*` 函数，它们是 `pseudoXOF` 的缓冲包装（`symmetric-shake.c:11-30,151-167`），不是 FIPS 202 SHAKE（sign-06-6）。

6. **(a) 所有等级的种子熵上限均为 256 位。** 规范 §2.3.1 接收 *n* 位主种子（故 n = 512 参数集为 512 位）；`crypto_sign_keypair` 从 DRNG 提取 `SEEDBYTES = 32` 字节（`params.h:6`、`sign.c`）。因此声称 384、512 位安全性的参数集，密钥生成仅有 256 位熵。类似地，§2.2.3 要求首阶段哈希映射到 `{0,1}^n`，但 `CTILDEBYTES` 为 32/48/48/64，仅在等级 128、512 等于 n/8。

**未验证。** 阅读了 NTT 常量（q = 2081281 时 `ROOT_OF_UNITY` 为 143389；q = 8380417、n = 512 时为 1718063）、`rounding.h` 的 `DECOMPOSE_M/A/S` 魔数除法三元组及 `ExpandA` 拒绝采样器，但未数值重推。未重新运行估算器，因此此处不判断声称的安全位数；KAT 一致（4/4）是上述偏离自洽的唯一端到端证据。
