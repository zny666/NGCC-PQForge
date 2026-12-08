# kex-03 CreTAKE：算法概要

[English](<pseudocode-en.md>)

一种**凭据类型化** AKE *套件*：四个双消息（2 轮）AKE 框架，分别对应长期凭据类型的每种有序组合，K 为 KEM 凭据、S 为签名凭据，使迁移中的部署能按两端实际持有的凭据选择框架。各框架均与具体原语无关：组合弱（IND-CPA）临时 KEM `wKEM`，以及 IND-CCA `KEM` 和/或 EUF-CMA `SIG` 后端，通过一次哈希 `H` 对身份（即公钥）、完整转录和**全部** KEM 派生秘密计算会话密钥。实例化层的 KEM 侧采用 PolarLAC 或 ZEN，签名侧采用 BiT，λ ∈ {128, 256, 512}，形成 25 个提交实例。

规范：`kex-03-spec.pdf`（39 页）。§3.1.1–3.1.4 图 1–4（四个框架）、§3.2 实例化、§4.3/表 1（实例命名）、§5.2 表 2–4（PolarLAC / BiT / ZEN 参数）、§6 表 6–8（各方带宽）。英文。

## 参数

后端原语（规范表 2、3、4），单位为字节：

| 原语 | λ=128 | λ=256 | λ=512 | λ=512* |
|---|---|---|---|---|
| PolarLAC (k, n, q) | (2, 256, 257) | (2, 512, 257) | (2, 1024, 257) | (2, 1024, 769) |
| PolarLAC pk / sk_CCA / ct | 530 / 1570 / 640 | 1060 / 3140 / 1280 | 2116 / 6276 / 2560 | 2522 / 6682 / 2970 |
| PolarLAC DFR / core-SVP (C/Q) | 2^-146, 132.5/122.6 | 2^-265, 261.6/240.8 | 2^-324, 512.1/482.5 | 2^-545, 527.1/484.7 |
| ZEN (n, q) | (512, 769) | (1024, 769) | (2048, 769) | — |
| ZEN pk / ct / DFR | 615 / 512 / 2^-128 | 1229 / 1024 / 2^-175 | 2458 / 2048 / 2^-179 | — |
| BiT (d, q, (n,m)) | (256, 26881, (3,3)) | (512, 119297, (3,3)) | (1024, 520193, (3,3)) | — |
| BiT pk / sig | 1048 / 1504 | 2144 / 3456 | 5056 / 6695 | — |
| BiT MLWE / MSIS core-SVP (C) | 129 / 157 | 256 / 301 | 512 / 597 | — |

套件级参数：会话密钥 `K_LEN = 2·|k_KEM|`（32 / 64 / 128 字节），所有后端的种子长度 `SEED_BYTES = 64`，所有框架均为 `passes = 2`。

长度（字节）：规范（pk/sk 见表 2/3/4，转录见表 6–8 的 `BW_I + BW_R`）与构建出的参考库对比。**全部 25 行精确一致**，因此仅给出一列 `spec == impl`；`st_A` 按框架自身状态定义（图 1–4）核对，每行也均一致。

| # | 实例（实现标签） | 规范名称（表 1） | 框架 | pk | sk | st_A | st_B | 消息总长 | ss |
|---|---|---|---|---|---|---|---|---|---|
| 1 | K2K-PLAC128 | K2K-PolarLAC-128 | K2K | 530 | 1570 | 720 | 32 | 2450 | 32 |
| 2 | K2K-ZEN128 | K2K-ZEN-128 | K2K | 615 | 1303 | 592 | 32 | 2151 | 32 |
| 3 | K2S-PLAC128-BiT128 | K2S-PolarLAC-BiT-128 | K2S | 1048 | 1864 | 1554 | 32 | 3314 | 32 |
| 4 | K2S-ZEN128-BiT128 | K2S-ZEN-BiT-128 | K2S | 1048 | 1864 | 1271 | 32 | 3143 | 32 |
| 5 | S2K-BiT128-PLAC128 | S2K-BiT-PolarLAC-128 | S2K | 1048 | 1864 | 720 | 32 | 3314 | 32 |
| 6 | S2K-BiT128-ZEN128 | S2K-BiT-ZEN-128 | S2K | 1048 | 1864 | 592 | 32 | 3143 | 32 |
| 7 | S2S-BiT128-ePLAC128 | S2S-BiT-ePolarLAC-128 | S2S | 1048 | 1864 | 64 | 32 | 4178 | 32 |
| 8 | S2S-BiT128-eZEN128 | S2S-BiT-eZEN-128 | S2S | 1048 | 1864 | 64 | 32 | 4135 | 32 |
| 9 | K2K-PLAC256 | K2K-PolarLAC-256 | K2K | 1060 | 3140 | 1376 | 64 | 4900 | 64 |
| 10 | K2K-ZEN256 | K2K-ZEN-256 | K2K | 1229 | 2605 | 1120 | 64 | 4301 | 64 |
| 11 | K2S-PLAC256-BiT256 | K2S-PolarLAC-BiT-256 | K2S | 2144 | 4160 | 3108 | 64 | 7076 | 64 |
| 12 | K2S-ZEN256-BiT256 | K2S-ZEN-BiT-256 | K2S | 2144 | 4160 | 2541 | 64 | 6733 | 64 |
| 13 | S2K-BiT256-PLAC256 | S2K-BiT-PolarLAC-256 | S2K | 2144 | 4160 | 1376 | 64 | 7076 | 64 |
| 14 | S2K-BiT256-ZEN256 | S2K-BiT-ZEN-256 | S2K | 2144 | 4160 | 1120 | 64 | 6733 | 64 |
| 15 | S2S-BiT256-ePLAC256 | S2S-BiT-ePolarLAC-256 | S2S | 2144 | 4160 | 64 | 64 | 9252 | 64 |
| 16 | S2S-BiT256-eZEN256 | S2S-BiT-eZEN-256 | S2S | 2144 | 4160 | 64 | 64 | 9165 | 64 |
| 17 | K2K-PLAC512 | K2K-PolarLAC-512 | K2K | 2116 | 6276 | 2688 | 128 | 9284 | 128 |
| 18 | K2K-PLAC512Star | K2K-PolarLAC-512* | K2K | 2522 | 6682 | 3098 | 128 | 10920 | 128 |
| 19 | K2K-ZEN512 | K2K-ZEN-512 | K2K | 2458 | 5210 | 2176 | 128 | 8602 | 128 |
| 20 | K2S-PLAC512-BiT512 | K2S-PolarLAC-BiT-512 | K2S | 5056 | 9024 | 6212 | 128 | 13931 | 128 |
| 21 | K2S-ZEN512-BiT512 | K2S-ZEN-BiT-512 | K2S | 5056 | 9024 | 5082 | 128 | 13249 | 128 |
| 22 | S2K-BiT512-PLAC512 | S2K-BiT-PolarLAC-512 | S2K | 5056 | 9024 | 2688 | 128 | 13931 | 128 |
| 23 | S2K-BiT512-ZEN512 | S2K-BiT-ZEN-512 | S2K | 5056 | 9024 | 2176 | 128 | 13249 | 128 |
| 24 | S2S-BiT512-ePLAC512 | S2S-BiT-ePolarLAC-512 | S2S | 5056 | 9024 | 64 | 128 | 18066 | 128 |
| 25 | S2S-BiT512-eZEN512 | S2S-BiT-eZEN-512 | S2S | 5056 | 9024 | 64 | 128 | 17896 | 128 |

每行均满足的交叉检查：`pk` 为两种凭据类型中 max(|pk_init|, |pk_resp|)；`st_B` = `ss` = `K_LEN` = 2·|k_KEM|；
`st_A` = |p̃k|+|s̃k|（K2S），= 64+|c_j|+|k_j|（S2K、K2K），= 64（S2S）；
全部 25 个实例的 `total msg` 均等于表 6/7/8 的 `BW_I + BW_R`（例如 530+2784 = 3314、2340+2560 = 4900、8811+9255 = 18066，以及三组 K2K-512 的 4676+4608 = 9284、5492+5428 = 10920、4506+4096 = 8602）。

## 伪代码：按框架参数化的统一骨架

四个框架共享接口 `(KG, Init, Der_resp, Der_init)`，均恰好有两条消息。以 **wKEM** 表示临时 IND-CPA KEM（作为 PKE 使用：`wGen / wEncaps / wDecaps`），**KEM** 表示 IND-CCA 长期 KEM（`Gen / Encaps / Decaps`），**2KEM** 表示双密钥 KEM（`Gen1 / Gen2 / 2Encaps / 2Decaps`），**SIG** 表示签名（`SGen / Sign / Ver`），`G` 为种子派生哈希，`H` 为密钥派生哈希。

```
KG(i):   i is an initiator  -> (sk_i, pk_i) ← KG_init   # Gen | Gen1 | SGen per framework
         i is a responder   -> (sk_j, pk_j) ← KG_resp   # Gen | SGen  per framework

Init(sk_i, pk_j)  ->  (M, st)                           # message 1, initiator
Der_resp(sk_j, pk_i, M)  ->  (M', K')                   # message 2, responder ACCEPTS here
Der_init(sk_i, pk_j, M', st)  ->  K  or  ⊥              # initiator ACCEPTS or aborts
```

| 步骤 | **K2S**（图 1）发起方=K，响应方=S | **S2K**（图 2）发起方=S，响应方=K | **K2K**（图 3）发起方=K，响应方=K | **S2S**（图 4）发起方=S，响应方=S |
|---|---|---|---|---|
| KG_init | Gen (KEM) | SGen (SIG) | Gen1 (2KEM) | SGen (SIG) |
| KG_resp | SGen (SIG) | Gen (KEM) | Gen (KEM) | SGen (SIG) |
| Init | `(s̃k,p̃k) ← wGen` | `r̃ ←$ R; (s̃k,p̃k) := wGen(G(sk_i,r̃));` `(c_j,k_j) = Encaps(pk_j);` `σ := Sign(sk_i, p̃k‖c_j)` | `r ←$ R; (s̃k,p̃k) := Gen2(G(r,sk_i));` `(c_j,k_j) = Encaps(pk_j)` | `r̃ ←$ R; (s̃k,p̃k) := wGen(G(sk_i,r̃));` `σ_i := Sign(sk_i, p̃k)` |
| M（消息 1） | `p̃k` | `p̃k ‖ c_j ‖ σ` | `p̃k ‖ c_j` | `p̃k ‖ σ_i` |
| st | `s̃k ‖ p̃k` | `r̃ ‖ c_j ‖ k_j` | `r ‖ k_j ‖ c_j` | `r̃` |
| Der_resp | `(c̃,k̃) = wEncaps(p̃k);` `(c_i,k_i) = Encaps(pk_i);` `σ := Sign(sk_j, p̃k‖c̃‖c_i)` | **`if Ver(pk_i, p̃k‖c_j, σ)=0: ⊥`**; `(c̃,k̃) = wEncaps(p̃k);` `k_j = Decaps(sk_j,c_j)` | `(c_i,k_i) = 2Encaps(pk_i, p̃k);` `k_j = Decaps(sk_j, c_j)` | **`if Ver(pk_i, p̃k, σ_i)=0: ⊥`**; `(c̃,k̃) = wEncaps(p̃k);` `σ_j := Sign(sk_j, p̃k‖c̃)` |
| M'（消息 2） | `c̃ ‖ c_i ‖ σ` | `c̃` | `c_i` | `c̃ ‖ σ_j` |
| K' | `H(pk_i,pk_j,p̃k,c̃,c_i,k_i,k̃)` | `H(pk_i,pk_j,p̃k,c̃,c_j,k_j,k̃)` | `H(pk_i,pk_j,p̃k,c_i,c_j,k_i,k_j)` | `H(pk_i,pk_j,p̃k,c̃,k̃)` |
| Der_init | **`if Ver(pk_j, p̃k‖c̃‖c_i, σ)=0: ⊥`**; `k̃=wDecaps(s̃k,c̃);` `k_i=Decaps(sk_i,c_i)` | `(s̃k,p̃k) := wGen(G(sk_i,r̃));` `k̃ = wDecaps(s̃k, c̃)` | `(s̃k,p̃k) ← Gen2(G(r,sk_i));` `k_i := 2Decaps(sk_i, s̃k, c_i)` | `(s̃k,p̃k) := wGen(G(sk_i,r̃));` **`if Ver(pk_j, p̃k‖c̃, σ_j)=0: ⊥`**; `k̃ = wDecaps(s̃k, c̃)` |
| K | 与 K' 相同的 H | 与 K' 相同的 H | 与 K' 相同的 H | 与 K' 相同的 H |

认证逻辑（§4.2）：签名认证 S 凭据持有者产生的转录组件；成功恢复向长期 KEM 公钥封装的秘密，认证 K 凭据持有者。对 IND-(St)AA 允许的每种揭示模式，各框架均至少保留一个隐藏的秘密贡献，并通过 `H` 将其绑定到身份和完整转录。

## 实现与规范对照

已检查：全部 25 个 `src/<label>/KEX_AlgorithmInstance.c` 和 `cretake_params.h`、`primitive_interfaces.h`、`twokem.c`/`twopke.c`（K2K），以及 `Common/primitives/{kem,sig}/` 下的后端参数头文件。四个框架的主体分别存于不同文件，但各实例间几乎相同，因此按*框架*（K2S、S2K、K2K、S2S）审查；实例差异仅为 `cretake_params.h` 的 typedef 和后端头文件。通过比较各框架 PolarLAC 与 ZEN 变体的差异，并在每个实例中搜索下述结构，验证了这一点。

一致项：
- **上方 25 行表格的所有长度均符合规范**，包括表 6–8 的各方带宽、表 2–4 的 PolarLAC/ZEN/BiT 公钥及密文长度、图 1–4 的状态布局，以及全部实例的 `passes = 2`。这是本批次长度对照最一致的候选。
- 各框架的消息布局、H 输入（作为*集合*）、每个角色选用的原语以及每次签名/验证的位置均符合图 1–4。
- 所有协议随机性均从已播种 DRNG 抽取（`get_random_number(&drng_algorithm, …)`）；协议层没有操作系统熵路径。
- 会话状态在使用后清零（`secure_bzero(sta, …)` / `secure_bzero(stb, …)`）。
- 异构框架如实处理 ICCS 元数据限制：`kex_get_pk_len_bytes()` 返回 `max(PKI_LEN, PKR_LEN)`，文件还导出注释明确的非 ICCS 访问器 `kex_get_pk_len_bytes_initiator/responder`（以及对应 sk 访问器）。

差异：

1. **(a) 严重问题：25 个实例中有 18 个响应方临时秘密仅有 64 位熵。** 每个 K2S、S2K 和 S2S 实例的响应方执行：
   ```c
   unsigned char buf[SEED_BYTES];                       /* SEED_BYTES == 64 for all backends */
   get_random_number(&drng_algorithm, buf, SEED_BYTES * 8ULL);     /* 64 random bytes */
   pseudoXOF((MSG_LEN_BYTES + SEED_BYTES) * 8, buf, SEED_BYTES, buf2);   /* <-- BUG */
   memcpy(k_tilde, buf2, MSG_LEN_BYTES);
   memcpy(seed_enc, buf2 + MSG_LEN_BYTES, SEED_BYTES);
   PKE_Encrypt(ct_tilde, tpk, k_tilde, seed_enc);
   ```
   `pseudoXOF` 的第三个参数为 **`msg_len_bits`**（`api/auxfunc.c:482`），却传入 `SEED_BYTES`，即在需要位数处使用字节数。XOF 因而只吸收 `(64+7)/8 = 8` 字节，即 **64 个随机字节中的 `buf[0..7]`**。wKEM 明文 `k̃` 与加密随机币 `seed_enc` 均为 64 位的确定性函数。
   * **S2S**（6 个实例）的 `K = H(pk_i, pk_j, p̃k, c̃, k̃)` 中，`k̃` 是*唯一*秘密。被动窃听者以 ≈2^64 工作恢复会话密钥：猜测 8 字节，重新运行 XOF，重新加密 `PKE_Encrypt(p̃k, k̃, seed_enc)` 并与观察到的 `c̃` 比较；匹配时计算 `H`。相对于声称的 128、256、512 位等级，这是 **2^64 复杂度下对会话密钥机密性的完全攻破**。
   * **K2S / S2K**（12 个实例）的 `K` 还混入来自长期 CCA KEM 的 `k_i`（或 `k_j`），因此纯被动攻击者仍被该 KEM 阻挡；但本应在长期密钥暴露后仍保密、提供 §4.2 所声称弱前向安全性的临时贡献，可在 2^64 下猜出。在允许揭示长期密钥的 IND-AA 新鲜性条件下，这些实例仅提供 64 位安全性。
   错误上方被注释的代码显示了原先正确版本（直接由 DRNG 抽取 `get_random_number(buf, MSG_LEN_BYTES*8)` 和 `get_random_number(seed_enc, SEED_BYTES*8)`）；引入 XOF 的重写也引入了单位错误。KAT 不受影响：这些值仍是 KAT 种子的确定性函数，因此任何数量的 KAT 测试都无法暴露该问题。七个 **K2K** 实例不包含此调用，不受影响。
   修复：传入 `SEED_BYTES * 8`。
2. **(a) 发起方种子派生中存在相同的位/字节混淆（不损害熵，但损害绑定）。** K2K、S2K 和 S2S 的发起方计算 `pseudohash(SEED_BYTES * 8, buf, SEED_BYTES + SKI_LEN, seed_kg)`，其中 `buf = r̃ (64 bytes) ‖ sk_i (SKI_LEN bytes)`。第三参数再次把**字节**数用作**位**数，只吸收前 `(SEED_BYTES+SKI_LEN)/8` 字节；λ=128 时，为 1928 字节中的 241 字节，即整个 64 字节种子加上 `sk_i` 的前 177 字节。临时密钥仍保留完整 512 位种子熵（无机密性损失），但 `G(sk_i, r̃)` 仅绑定长期秘密的前缀，与图 2–4 不符。
3. **(a) S2S `Der_init` 的检查顺序颠倒：先执行仅 CPA 安全的解密，再验证签名。** 图 4 的 `Der_init` 为：重新生成 `(s̃k,p̃k)`；**第 3 行** `if Ver(pk_j, p̃k‖c̃, σ_j) = 0: return ⊥`；**第 5 行** `k̃ = wDecaps(s̃k, c̃)`。两个 S2S 实例均反过来执行（`CreTAKE-S2S-BiT128-eZEN128` 先 `pke_dec(tsk, ct_tilde, k_tilde)` 再 `sig_verify(...)`；ePolarLAC 变体相同）。坏签名仍令函数返回 −1，因此最终结果相同，但未经认证的密文在认证前已送入 CPA 安全解密；若泄露任何失败或计时信号，这正是反应/解密失败攻击所需的形态。K2S 的 `Der_init` 顺序正确（先验证再解密），表明同一代码库的其他位置理解这一要求。
4. **(a) H 输入顺序不符合规范。** 图 1–4 定义 `H(pk_i, pk_j, p̃k, …, k_i, k̃)`；`derive_session_key()` 却拼接 `p̃k ‖ pk_i ‖ pk_j ‖ c̃ ‖ c_i ‖ k̃ ‖ k_i`，把临时公钥移到最前，并交换两个秘密的顺序。字段集合和所有长度固定，因此编码仍无歧义，双方也一致；但这不是规范顺序，哈希输入前也没有域分离标签。
5. **(b) 命名不一致。** 表 1 的实例名称（`K2S-PolarLAC-BiT-128` 等）与随附的 `ALGORITHM_INSTANCE` 字符串（`CreTAKE-K2S-PLAC128-BiT128` 等）不符，512* 实例名为 `CreTAKE-K2K-PLAC512Star`。无害，但无法机械匹配 KAT 文件名与规范表格。
6. **（信息项）未验证调用方提供的长度。** K2S 的 `kex_derive_ss_a` 以 `mb_len_bytes - C_TILDE_LEN - C_I_LEN` 计算签名长度，未检查下界（过短消息导致无符号减法下溢）；`kex_generate_pass2_msg_b` 用 `calloc` 分配 `m1_len_bytes` 长的 `tpk` 缓冲区，却在 `derive_session_key` 中读取 `TPK_LEN` 字节。多数其他长度参数被转为 `(void)`。ICCS 驱动始终传入声明长度，因此无法从该驱动触发。
7. **（信息项）K2K 在 `Der_resp` 中忽略后端返回码。** `kex_generate_pass2_msg_b` 丢弃 `twokem_enc` 和 `kem_dec` 的结果；对隐式拒绝 KEM 而言，这是预期行为（响应方使用伪随机 `k_j` 继续，最终密钥不匹配），但并非图 3 的 `k_j := Decaps(sk_j, c_j)` 对失败解封装所暗示的行为。
8. **（信息项）通过偏移从私钥恢复公钥。** `memcpy(pkb, skb, PKR_LEN)`（BiT）和 `memcpy(pkI, ska + TSK_LEN, PKI_LEN)`（PolarLAC/ZEN）均假定后端的特定私钥内部布局，而未使用访问器。对随附后端正确，对其他后端则会静默出错。

未验证：按照规范自身处理方式，将 PolarLAC、ZEN 和 BiT 原语核心视作黑盒（§3.2“这里只给出框架，省略内部细节”）；未将 K2K-PolarLAC-512 和 512* 使用的两个紧凑双密钥构造（`twokem.c` + `twopke.c`）与图 8、9 核对；未重算这两个实例声称的 DFR 界 2^-175 / 2^-328；未审查 §5.1 的 IND-(St)AA 证明。逐行阅读四个 λ=128 框架文件，并在全部 25 个实例中针对发现 1–4 的结构定向搜索，确认发现 1 存在于全部 18 个非 K2K 实例，在全部 7 个 K2K 实例中均不存在。
