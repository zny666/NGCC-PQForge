# sign-18 Origami：算法概要

[English](pseudocode-en.md)

Origami 是 Oil-and-Vinegar 族的多变量二次（MQ）签名，但将全局油空间替换为 *d+1 个局部区域*，各区域有自身隐藏的局部矩阵代数 `K_{j,i} = F_q[T_{j,i}]`、私有油坐标划分和私有采样/求解划分。签名按区域依次求解线性方程；验证执行普通的哈希后 MQ 求值检查 `P_pub(σ) = t`，不暴露油结构。安全性依赖隐藏结构不可区分性及多目标 MQ 求逆（规范 §4.1）。公钥为*压缩形式*：4 字节参数 id、公开扩展种子和显式残余系数向量；私钥*仅*为主种子。

规范：`sign-18-spec.pdf`（56 页），§2（协议）、算法 1–5、§3.2（大小）。

## 参数

| 参数 | Origami-128 | Origami-256 | Origami-384 | Origami-512 | 含义 |
|---|---|---|---|---|---|
| q | 16 | 16 | 16 | 16 | 基础域 F_q，每个元素 4 位 |
| d | 3 | 6 | 8 | 9 | 主局部区域（+1 个尾部区域） |
| k | 2 | 5 | 7 | 8 | 每个主区域的局部副本数 |
| N | 200 | 968 | 1800 | 2312 | 公开输入维度，`N = 32dk + 8` |
| M | 104 | 488 | 904 | 1160 | 公开输出维度，`M = 16dk + 8` |
| l_j | 2 | 2 | 2 | 2 | 隐藏局部代数的矩阵维度 |
| µ_red | 49 | 81 | 114 | 146 | 约减参数（规范表 2） |
| κ_sk = κ_pk = λ_salt | 128 | 256 | 384 | 512 | 位（16/32/48/64 B） |
| \|I_res\| | 5952 | 29864 | 55776 | 71712 | 残余系数位置 |
| 声称的安全性 | 128 / 64 | 256 / 128 | 384 / 192 | 512 / 256 | 经典 / 量子位数 |

Origami-128 的各区域参数（规范 §2.2 记号，实现 `origami_params.h`）：主区域 `(k,v,o,m,l,a,b,δ) = (2,3,5,8,2,8,32,0)`，尾部 `(1,0,2,2,2,0,8,0)`；均满足规范约束 `a_j + b_j = k_j o_j l_j²` 和 `b_j ≥ M_j + δ_j`（式 6）。

大小（字节），规范（§3.2 表 3–4）与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Origami-128 | 2996 | 2996 | 16 | 16 | 116 | 116 | 是 |
| Origami-256 | 14968 | 14968 | 32 | 32 | 516 | 516 | 是 |
| Origami-384 | 27940 | 27940 | 48 | 48 | 948 | 948 | 是 |
| Origami-512 | 35924 | 35924 | 64 | 64 | 1220 | 1220 | 是 |

`|pk| = 4 + κ_pk/8 + |I_res|/2`、`|sk| = κ_sk/8`、`|sig| = ⌈N/2⌉ + λ_salt/8`。极小的私钥（Origami-128 为 16 B）体现了设计核心：据规范式 (52)，`sk = seed_sk` 且不含其他内容，隐藏局部代数、油坐标置换、采样/求解划分和中心映射都在每次签名时从该种子*重新推导*（规范 §2.6.2）。验证端所需的全部公开数据是 MQ 映射 `P_pub`，其本身也压缩为 `seed_pk` 加残余向量 `R_pk`。

## 伪代码

### KeyGen：规范算法 3（§2.6.1）
```
seed_sk  <-$ {0,1}^κ_sk
seed_pk    <- Expand(seed_sk, "pk-seed"    ‖ param_id ‖ λ_sec ‖ κ_pk/8, κ_pk/8)   (55)
seed_coeff <- Expand(seed_sk, "coeff-seed" ‖ param_id ‖ λ_sec ‖ κ_sk/8, κ_sk/8)   (58)
for j = 1..d+1:
    for i = 1..k_j: (S,C,T,K)_{j,i} <- SampleHiddenLocalAlgebra(seed_sk, j, i, l_j)   [Alg 1]
    ρ_j : Z_j -> (U_j, W_j)  via  π_j^oil = Permute(seed_sk, "oil-partition"‖param_id‖j, k_j o_j l_j²)
for j = 1..d+1:                       # central map, affine in the solved part
    generate D_j, A_j  with  F^(j)(Y^(≤j)) = D_j(X_j) + A_j(X_j)·W_j,  no quadratic W_j term
I_all  <- ordered public coefficient-position universe;  I_elig ⊆ I_all (affine positions)
I_res  <- SelectRes(params, seed_pk) ⊆ I_elig ;  I_seed <- I_all \ I_res
R_pk   <- ExpandToField(seed_coeff, "Rpk-coeff" ‖ param_id ‖ λ_sec ‖ |I_res|, |I_res|)   (59)
P_pub  <- P_seed(seed_pk on I_seed) + Embed_{I_res}(R_pk)
return pk = LE32(param_id) ‖ seed_pk ‖ EncodeVec16(R_pk)  (51),   sk = seed_sk  (52)
```
算法 1（`SampleHiddenLocalAlgebra`）：从 `Expand(seed_sk,"embed-S"‖j‖i‖r_S)` 拒绝采样 `S_{j,i}`，直到其特征多项式不可约；随后从 `"embed-C"` 采样 `C_{j,i}`，直到可逆；`T = C⁻¹SC`、`K = F_q[T]`。

### Sign：规范算法 4（§2.6.2）
```
parse sk = seed_sk; re-derive seed_pk, Π_pub = Permute(seed_pk,"secret-to-public",N),
       seed_coeff, I_res, R_coeff, and all hidden local data from seed_sk     (pk is NOT an input)
salt <-$ {0,1}^λ_salt ;  h_µ <- H_msg(µ) ∈ B^64
t    <- HashToFieldVector("target" ‖ h_µ ‖ salt, M, F_q) ;  split t = (u^(1),...,u^(d+1))
Y^(<1) <- ∅
for j = 1..d+1:
    repeat
        V_i^(j) <-$ K_{j,i}^{v_j}  (i = 1..k_j);   U_j <-$ F_q^{a_j}
        X_j <- (Y^(<j), V_1^(j),...,V_{k_j}^(j), U_j)
        W_j <- SolveLocalZone(D_j, A_j, X_j, u^(j))          [Alg 2]
    until W_j != ⊥
    Z_j <- ρ_j^{-1}(U_j, W_j);  assemble Y^(j);  Y^(<j+1) <- (Y^(<j), Y^(j))
y <- Flat(Y) ∈ F_q^N ;  σ <- Π_pub(y)
return sig = EncodeVec16(σ) ‖ salt
```
算法 2（`SolveLocalZone`）：`d_j = D_j(X_j)`、`B_j = A_j(X_j)`、`rhs = u^(j) − d_j`；若 `rank(B_j) ≠ M_j` 则返回 ⊥，否则取 `B_j W = rhs` 的一个特解 `W_j⁰` 和一个随机核元素 `z_j`，返回 `W_j = W_j⁰ + z_j`。

### Verify：规范算法 5（§2.6.3）
```
parse pk = (params, seed_pk, R_pk);  derive N, M, I_all, I_elig
I_res <- SelectRes(params, seed_pk);  I_seed <- I_all \ I_res
P_seed <- seed-defined coefficients from seed_pk on I_seed
Π_pub  <- Permute(seed_pk, "secret-to-public", N)
P_pub  <- P_seed + Embed_{I_res}(R_pk)          # in the coordinate order induced by Π_pub
h_µ <- H_msg(µ);  t <- HashToFieldVector("target" ‖ h_µ ‖ salt, M, F_q)
return [ P_pub(σ) == t ]
```

### 哈希（规范 §2.4）
```
Expand(seed, ctx, L) = H(seed ‖ ctx ‖ enc(L))[1..8L]      (25)
H_λ(ctx, X)          = H(ctx ‖ enc(λ) ‖ X)[1..λ]          (24)
H = extendable-output function; spec §2.4.1: "H may be instantiated by SHAKE256".
```

## 实现与规范对照

- **已检查。** `src/<inst>/origami_ref.c`（867 行）实现全部 KeyGen（`genkeys`，第 699 行）、Sign（`sign`，753）、Verify（`verify`，850）、算法 1（`gen_hidden_algebra`，340）、算法 2（`solve_rect_random`，611，采用高斯消元并从 PRF 流填充自由变量）、`SelectRes`（秩/步长调度，约第 180–216 行）、`Π_pub`（`derive_public_permutation`，438）。`SIG_AlgorithmInstance.c` 是 NGCC ABI 适配层；从共用 DRNG 获取 `seed_sk` 和 `salt`。
- **参数抽查（全部四个 `origami_params.h` 中抽查 `ORIGAMI_q`、`MU_RED`、`MAIN_ZONES`=d、`MAIN_K`=k、`SEED_SK/PK/SALT_BYTES`、`RPK_BYTES`）。** 均与规范表 2–3 一致，例如 Origami-384：`d=8, k=7, µ_red=114, seeds 48 B, RPK 27888`。推导的 `ORIGAMI_N/M`（`origami.h:51-52`）精确复现 `N = 32dk+8`、`M = 16dk+8`，各实例的 `NUMGF_RPK = 2·RPK_BYTES` 都等于规范的 `|I_res|`。**所有大小均一致：**上表全部 12 个规范/实现大小单元格一致。
- **偏差 (a)，哈希原语。** 规范指定 SHAKE256；构建采用 ICCS 竞赛原语。`symmetric_iccs.c` 基于 `pseudoXOF()`（`auxfunc.h:44`）定义 `shake256_init/absorb/squeeze`；`shake_absorb`（`symmetric_iccs.c:42-51`）将输入缓存在固定的 208 字节区域，丢弃超出部分。消息摘要为 `pseudohash(512 bits, …)`（`SIG_AlgorithmInstance.c:51,80`），并非 SHAKE。64 字节摘要长度与规范 `h_µ ∈ B^64` 一致，但函数不一致。规范“可实例化为”的措辞使该选择可能被允许，但以 SHAKE 命名的符号有误导性。
- **偏差 (b/c)，签名随机性。** 规范算法 4 第 16–18 行均匀随机采样醋变量和 `U_j`，算法 2 第 8 行采样随机核元素。实现从 `seed_sk` 确定性推导全部这些值：`sample_zone_known`（第 530 行）使用标签 `"sign-known" ‖ zone ‖ attempt ‖ digest ‖ salt`，`solve_rect_random` 使用 `"kernel-sample" ‖ …`（第 678 行）。随机性仅来自新鲜 `salt`。Origami-512 的两条流吸收 218 和 221 字节（种子 ‖ 标签 ‖ 三个 u32 ‖ 分组计数器 ‖ 摘要 ‖ 盐），超过适配层的 208 字节，因此最后 10 和 13 个盐字节未进入流；目标哈希吸收完整盐，Origami-128/256/384 均未超限（sign-18-7）。这是合理的对冲/去随机化构造，但与规范文本不同，且规范未描述。
- **偏差 (b)，有偏采样。** `origami_ref.c:554` 强制首个采样油坐标非零（`if (i == 0 && u == 0) u = 1;`）。因此 `U_j` 在 `F_q^{a_j}` 上并不均匀；规范（式 61）要求均匀。规范未解释。
- **规范未规定的限制。** `validate_params`（`origami_ref.c:108`）拒绝任何 `l_j != 2`，`MAX_SIGN_ATTEMPTS = 8192`（第 12 行）限制规范无界的 `repeat … until W_j != ⊥` 循环；达到上限后的失败行为未规定。
- **记录绑定。** `hash_to_field` 仅吸收 `"target" ‖ digest ‖ salt`（第 515 行），与规范算法 4 第 10 行一致，即公钥*未*绑定到目标中。与规范一致，但多目标/多用户问题仍未解决；见 `security_findings.md`（`fiat-shamir-transcript-binding`、`not_tested`）。
- **KAT 覆盖（已知，未重新调查）。** 提交的 `Implementations and Test_Vectors/Test_Vectors/KAT_SIG_Origami-*.txt` 每份仅有**一条记录**（`Count = 0`），因此统一测试框架使用 `--count 1`（见 `sign-18/Makefile`）。全部四个实例通过，但每组参数一条记录作为一致性证据显得薄弱。
- **未验证。** `D_j`/`A_j` 的精确构造（规范算法 3 第 11 行仅作描述，规范从未给出中心映射的具体系数生成方法）、`SelectRes` 秩/步长调度与规范抽象 `SelectRes` 的对应，以及实现系数调度与规范 `I_elig` 定义的对应。这些确为规范缺口：§2.3/§2.6.1 规定中心映射的*约束*，而非生成算法。
