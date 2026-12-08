# kem-16 HARE：算法概述

[English](pseudocode-en.md)

HARE 是 HQC 式编码 KEM：在准循环环 R = F2[x]/(x^n − 1) 上构造 IND-CPA PKE，其困难性为准循环伴随式译码（2-QCSD）；通过 HHK 形式的 Fujisaki–Okamoto 变换提升至 IND-CCA2，采用隐式拒绝及盐。相对 HQC 的三个变化是：(i) *非对称*误差权重（密钥及 r 向量使用 w、w_r，e 使用更大的 w_e）；(ii) 对重复 Reed–Muller 内码进行*距离感知擦除解码*（最优两个距离差在阈值 α 内时输出 ⊥，而非最近码字，使外层 RS 码可采用擦除解码）；(iii) 用半径 2 的 KR [51,41] 覆盖码压缩 v 的前 l2 位。

规范：`kem-16-spec.pdf`（22 页，v1.5），§3（算法 1–8：伴随式表译码、RM Decode′、PKE.Keygen/Encrypt/Decrypt = 算法 3–5、KEM.Keygen/Encaps/Decaps = 算法 6–8），§4 表 2–3（参数及大小）。

## 参数

实际构建实例按经典安全级别对应规范六组参数中的：HARE-128 = **HARE-2**，HARE-256 = **HARE-5**，HARE-384 = **HARE-7**，HARE-512 = **HARE-9**。

| 参数 | HARE-128 (=HARE-2) | HARE-256 (=HARE-5) | HARE-384 (=HARE-7) | HARE-512 (=HARE-9) | 含义 |
|---|---|---|---|---|---|
| n | 20899 | 52379 | 104869 | 173981 | QC 环长度 |
| k | 128 b (16 B) | 256 b (32 B) | 384 b (48 B) | 512 b (64 B) | C1 的消息维度 |
| w = w_r | 79 | 131 | 193 | 259 | (x,y) 及 (r1,r2) 的权重 |
| w_e | 145 | 224 | 361 | 449 | e 的权重 |
| n1（RS 长度） | 32 | 81 | 91 | 151 | 外层 Reed–Solomon |
| n2（RM 长度） | 640 | 640 | 1152 | 1152 | 内层重复 Reed–Muller |
| α | 11 | 9 | 15 | 13 | Decode′ 中的擦除阈值 |
| 覆盖码 | [51,41] R=2 | [51,41] R=2 | [51,41] R=2 | [51,41] R=2 | C2 使用的 KR 码 |
| \|seed\|=\|salt\|=\|K\| | 16 | 32 | 48 | 64 | 与经典级别一致 |
| 经典 / 量子安全性 | 128 / 80 | 256 / 128 | 384 / 192 | 512 / 256 | 位数（规范表 2） |
| DFR | < 2⁻¹³⁰ | < 2⁻²⁵⁸ | < 2⁻³⁸⁴ | < 2⁻⁵¹⁹ | 规范自身的界 |

尺寸（字节），规范表 3 与构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| HARE-128-kr | 2629 | 2629 | 2677 | 2677 | 4688 | 4688 | 16 | 16 | 是 |
| HARE-256-kr | 6580 | 6580 | 6676 | 6676 | 11790 | 11790 | 32 | 32 | 是 |
| HARE-384-kr | 13157 | 13157 | 13301 | 13301 | 23693 | 23693 | 48 | 48 | 是 |
| HARE-512-kr | 21812 | 21812 | 22004 | 22004 | 39294 | 39294 | 64 | 64 | 是 |

## 伪代码

### PKE.Keygen（规范算法 3）
```
1  seed_dk, seed_ek <- I(seed_PKE)
2  ctx_dk <- XOF.Init(seed_dk) ; ctx_ek <- XOF.Init(seed_ek)
3  y <- SampleFixedWeightVec(ctx_dk, R_w)
4  x <- SampleFixedWeightVec(ctx_dk, R_w)
5  dk_PKE <- seed_dk
6  h <- SampleVec(ctx_ek, R)
7  s <- x + h·y
8  ek_PKE <- (seed_ek, s)
```

### PKE.Encrypt（规范算法 4）
```
 1  seed_ek <- ek_PKE[0 : |seed|-1] ; ctx_ek <- XOF.Init(seed_ek)
 2  h <- SampleVec(ctx_ek, R) ;  s <- ek_PKE[|seed| : …]
 3  ctx_θ <- XOF.Init(θ)
 4  e  <- SampleFixedWeightVec(ctx_θ, R_{w_e})      # spec order: e, r1, r2
 5  r1 <- SampleFixedWeightVec(ctx_θ, R_{w_r})
 6  r2 <- SampleFixedWeightVec(ctx_θ, R_{w_r})
 7  u <- r1 + h·r2
 8  v <- m·G1 + Truncate(s·r2 + e, l1)              # l1 = n1·n2
 9  v1 <- v[0, l2-1] ; v2 <- v[l2, l1-1]            # l2 = n_cov·⌊l1/n_cov⌋
10  m̃ <- C2.Decode(v1)                              # KR covering code, compression
11  c <- (u, m̃, v2)
```

### PKE.Decrypt（规范算法 5）
```
1  ctx_dk <- XOF.Init(dk_PKE) ;  y <- SampleFixedWeightVec(ctx_dk, R_w)
2  parse c = (u, m̃, v2)
3  ṽ <- (m̃·G2 ‖ v2)
4  m <- C1.Decode(ṽ − Truncate(u·y, l1))
```
`C1` = RS(n1,k) ∘ 重复 RM(n2)；`C1.Decode` 运行 RM `Decode′`（算法 2），当最近两个码字的距离差小于 α 时返回 ⊥（擦除），随后运行 RS 解码器，当 2g + h ≤ n1 − k 时可纠正 g 个错误及 h 个擦除。

### KEM.Keygen / Encaps / Decaps（规范算法 6–8，带隐式拒绝的 FO）
```
Keygen:                                  Encaps(ek):
 1 seed_KEM <-$ B^{|seed|}                1 m    <-$ B^{|K|}
 2 ctx <- XOF.Init(seed_KEM)              2 salt <-$ B^{|salt|}
 3 seed_PKE <- XOF.GetBytes(ctx,|seed|)   3 (K,θ) <- G( H(ek) ‖ m ‖ salt )
 4 σ        <- XOF.GetBytes(ctx,|K|)      4 c_PKE <- PKE.Encrypt(ek, m, θ)
 5 (ek,dk_PKE) <- PKE.Keygen(seed_PKE)    5 c_KEM <- (c_PKE, salt)
 6 dk_KEM <- (ek, dk_PKE, σ, seed_KEM)    6 return (K, c_KEM)

Decaps(dk, c):
 1 parse dk = (ek, dk_PKE, σ, …) ;  parse c = (c_PKE, salt)
 2 m' <- PKE.Decrypt(dk_PKE, c_PKE)
 3 (K',θ') <- G( H(ek) ‖ m' ‖ salt )
 4 c'_KEM <- (PKE.Encrypt(ek, m', θ'), salt)
 5 K̄ <- J( H(ek) ‖ σ ‖ c_KEM )
 6 if m' = ⊥ or c'_KEM != c_KEM :  K' <- K̄
 7 return K'
```

散列：规范将 XOF、G、H、I、J 保持为抽象接口，交由 ICCS API 实现。提交代码（`common/symmetric_api_pkc.c`，`-DHARE_SYMMETRIC_MODE_B`）将五者全部实例化为 ICCS `pseudoXOF`，使用显式单字节域分离符（PRNG 0xB0、XOF 0xB1、H 0xB2、I 0xB3、G 0xB4、J 0xB5），并从 `drng_algorithm` 获取系统随机性。

## 实现与规范的对照

已检查：全部四个实例的 `HARE-<n>/kr/{parameters.h,api.h,KEM_AlgorithmInstance.c}`，以及共享核心 `_shared/hare_core/common/{kem.c,symmetric_api_pkc.c,code.c,parameter_contract.c}` 与 `_shared/hare_core/ref/{hqc.c,vector.c,parsing.c,reed_muller.c,
reed_solomon.c,compression_kr.c,gf.c,gf2x.c}`。未执行。

一致之处：
- `parameters.h` 的每个参数均匹配规范表 2 的对应行（n、w = ω、w_r、w_e、n1、n2、α；`PARAM_K` 是以*字节*为单位的 k，即 k/8）。覆盖码为 `PARAM_COMP_N 51 / PARAM_COMP_K 41 / PARAM_COMP_R 2`，即 §3.1 的 KR [51,41] 码。RS 域为 `PARAM_GF_POLY 0x11D`，对应 §3.2.2 规定的 1 + α² + α³ + α⁴ + α⁸。已检查全部四个实例。
- §4.2 的大小公式精确复现表 3 及库：
  pk = |seed| + ⌈n/8⌉，sk = pk + 3·|seed|，ct = ⌈n/8⌉ + ⌈(nm + nv2)/8⌉ + |salt|，
  其中 nm = 41·⌊l1/51⌋，nv2 = l1 − 51·⌊l1/51⌋。
- FO 变换完整且正确：`crypto_kem_dec_status`（common/kem.c）重算 (K',θ')，重新加密，通过常数时间 `vect_compare` 比较完整密文（当且仅当相等返回 0），再用无分支掩码选择 K' 或 K̄ = J(H(ek)‖σ‖c)（`result |= compare_fail; result -= 1;` 产生 0xFF 或 0x00，两输入均在 {0,1} 内）。盐在重新加密前从收到的密文复制，因此替换盐会由比较发现。
- `parameter_contract.c` 将大小与形状关系转为编译时断言（n 为奇数、n1 ≤ 255、n2 ≡ 0 mod 128、l1 ≤ n、l2 = 51·⌊l1/51⌋、API 字节数），因此参数设置错误将无法构建。
- 随机性：`prng_get_bytes` 即 `get_random_number(&drng_algorithm, …)`（symmetric_api_pkc.c:90），使用带种子的 ICCS DRNG，用于 Keygen 的 `seed_KEM` 及 Encaps 的 `m`/`salt`。未编译任何操作系统熵路径。
- `kem_enc`/`kem_dec` 对照 `kem_get_*_len_bytes()` 检查提供的密钥/密文长度，不匹配时返回 −2；`kem_dec` 在重新加密失败时返回 −1（仍写入隐式拒绝密钥）。

差异：
- **(a) 从 ctx_θ 抽取 e、r1、r2 的顺序不同于算法 4。** 规范依次抽取 e（第 6 行）、r1（7）、r2（8）；`hqc_pke_encrypt`（ref/hqc.c:115-117）按 **r2、e、r1** 抽取。由于 Encaps 及 Decaps 重新加密以相同方式调用加密，实现内部一致且可复现 KAT；但按算法 4 编写的独立实现对相同 (m, θ) 会产生不同密文及共享秘密。这是破坏互操作性的偏差，而非安全性偏差。
- **(b，规范) §4.2 的密文大小公式错误。** `|c_KEM| = ⌈n/8⌉ + ⌈(l1 − l2 + k2·⌊l1/n2⌋)/8⌉ + |salt|` 使用 n2（RM 长度），正确位置应是覆盖码长度 n_cov = 51：HARE-2 得到 41·⌊20480/640⌋ = 1312 位，而非 41·⌊20480/51⌋ = 16441。表 3 的数值（4688）匹配正确公式及代码；只有展示的公式错误。
- **(b，规范) 表 1 与表 2 的外层 RS 码不一致。** 表 1 列 RS-S1 (n=40, k=16)、RS-S3 (n=50, k=24)、RS-S5 (n=70, k=32)，表 2 的 n1 列对 HARE-1/2/3/5/7/9 则给出 41、32、51、81、91、151。实现遵循表 2（`PARAM_N1` = 32 / 81 / 91 / 151），`PARAM_DELTA = (n1 − k)/2` 为相应纠错能力。表 1 描述的码未被任何随附参数集使用。
- **(a，轻微) `hqc_pke_decrypt` 总返回 0**（ref/hqc.c:219），因此 PKE 从不报告算法 8 第 11 行的 `m' = ⊥` 分支。实际解码失败仍由重新加密比较发现，隐式拒绝仍触发；但此时代码的 `result` 变量没有作用。
- **(a，轻微，侧信道) 密钥生成使用可变时间采样器。** `hqc_pke_keygen` 对秘密 x 和 y 调用 `vect_sample_fixed_weight1`，它采用拒绝采样加 O(w²) 重复扫描，循环次数依赖数据（ref/vector.c:62-93）；`hqc_pke_decrypt` 每次解封装再次为 y 调用它（ref/hqc.c:185、ref/parsing.c:53-56）；加密使用常数时间 `vect_sample_fixed_weight2`（HQC 的 ePrint 2021/1631 算法 5）。规范未规定常数时间要求，但这种不对称意味着长期秘密的支撑集采用可变时间采样。
- **（轻微，可移植性）`vect_generate_random_support2` 将 `uint32_t[]` 转为 `uint8_t*` 来接收 XOF 输出**（ref/vector.c:107），因此采样的支撑集依赖小端序。这继承自 HQC 参考实现；构建目标均为小端序。
- 已知打包说明（已记录于 RESULTS.md）：候选自身的 `_shared/api_pkc/drng.c` 和 `auxfunc.c` 是官方文件的轻微修改副本（无未定义行为的 `rotl32`）；测试框架链接官方 `api/` 副本，输出等价。

未验证：已阅读 `ref/reed_muller.c` 中擦除解码 Decode′ 阈值逻辑及 `ref/reed_solomon.c` 中可容忍擦除的 RS 解码器的结构，但未按 §3.2 解码条件核对；未重新推导 KR 伴随式表（`kr_syndrome_table_generated.h`）。未审计 §5/§6 的 DFR 分析。
