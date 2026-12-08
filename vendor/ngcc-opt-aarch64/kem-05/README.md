# BIKE/MLThre AArch64 优化实现

[English](README-en.md)

三个参数均已通过正式构建、独立数学 oracle、完整严格 KAT、ABI、保护页与
协议回归。四轮独占端到端测量各采用 30 样本 × 3 批次，原始样本已独立重算。
完整性能表仅替换本候选的 12 个操作条目，保留全表 2,050 个条目。

## 范围与来源

原实现为 `vendor/ngcc/kem-05/Implementations/reference/ntl.c`，接口取自同目录
`ntl.h`。三个入口由 `kem-05/Makefile` 的 `BIKE_SRCS` 与参数定义确定：

| 实例 | r | R_SIZE | ELL_SIZE | PK/SK/CT/SS 字节 |
|---|---:|---:|---:|---|
| BIKE_v2_128 | 12323 | 1541 | 32 | 1541/3114/1573/32 |
| BIKE_v2_256 | 40973 | 5122 | 32 | 5122/10276/5154/32 |
| BIKE_v2_512 | 150001 | 18751 | 64 | 18751/37566/18815/64 |

`implementation.json` 每档只增加 `ntl.c` 替换。原 `auxfunc.c`、`drng.c`
替换与 `asm/sm3.S` 保持已发布内容，依赖 `_shared/sm3`。
三个 glue 的静态断言固定真实参数映射；公共函数签名与打包结构保持原样。
架构限定 AArch64、小端、AdvSIMD，沿用父构建器已有 `FEAT_SHA3` 门禁。

## GF(2) 实现

`poly/ntl_core.inc` 沿用参考扩展 Euclid 与稀疏乘法算法：

- 将 r 位多项式装入清零的 64 位字数组，仅复制有效字节并掩掉尾位。
- 计算 `x^s p mod (x^r+1)` 时，将左移与回卷窗口异或；每次 NEON
  处理两个 64 位字，尾部仅写对象内的实际字节。
- 乘法只扫描稀疏操作数的有效支持位，使用 `ctzll` 和清最低置位枚举。
- 逆元的 u/v、g1/g2 交换使用指针；v 的次数缓存到下次交换，
  u 的次数搜索从已知上界向下进行；移位异或只扫描源的有效次数。
- 加法与 split 保留逐字节/逐位顺序；乘法输出与输入重叠时保留逐位路径。
  参考的先清输出再读输入顺序保留，包含精确别名与部分重叠的特殊结果。

乘法每个稀疏位的旋转由 r 次逐位读写改为约 r/64 个字窗口操作。
正式模块已通过生成指令与 ABI 检查，端到端实测结果见下表。
Euclid 迭代、支持位枚举与原协议仍含秘密相关控制流；本候选没有恒时声明。
参数、采样、ML 模型、解码阈值、reference、KAT、FO 协议和 packing 均未更改。

## 独立 Oracle

- `tools/poly_oracle.c` 调用真实每档 glue 的 `ntl_*`。乘法与旋转由独立
  系数卷积计算；逆元包含独立三项式周期解和单项式倒数；加法与 split
  按系数核对。参考对象只重命名四个公共符号，作为差分与重叠行为对照。
- `tools/rotation_probe.c` 仅为内部旋转提供测试入口，避免数学工具绕过真实接口。
- `tools/guard.h` 每个对象独立 mmap，首端/末端各一轮保护页与区域 canary，
  覆盖实际 R_SIZE/N_SIZE、非对齐尾端与输入/输出边界。
- `tools/abi_probe.S` 在真实回调前设置 x19-x28、d8-d15 低半部，
  检查返回后寄存器与 SP/x29；不使用 Darwin 保留的 x18。
  C 工具覆盖四个 ntl 接口，以及 SM3 单路/四路压缩。
  SM3 结果由 OpenSSL SM3 对四条不同消息独立验证。
- `tools/protocol_probe.c` 分别链接 reference 与完整候选，比较 PK/SK/CT/SS
  全字节、返回码、长度、ICCS DRNG 三个字段、NIST DRBG 字段和后续随机输出。
  包含有效密文、c0/c1 损坏、尾位、全零/全 ff、错误长度和 SS/CT 精确别名。
  全零密文的 sigma 回退密钥通过独立 OpenSSL SM3/HMAC 重算；
  512 位 pseudohash 对应参考 `auxfunc.c:pseudohash_512` 的固定 key 和 0x0200 域。

## 验证与测量

128、256、512 三档均已执行原生 `check` 与 `extended`，包含全部 r 个旋转
偏移、数学差分、输入输出重叠、寄存器与栈、保护页和完整协议逐字节对照。
候选、已发布前驱及冻结参考实现的三档完整 KAT 均匹配原始严格摘要。
正式模块验证沿用 `FEAT_SHA3`，核对实际 SM3 的 EOR3 与单路/四路入口；
原先要求该 SM3 同时出现 XAR/BCAX 的失败门禁及修正记录已保留。

以下为原生验证入口。计时应独占运行，验证与编译安排在计时窗口之外：

```sh
make -f vendor/ngcc-opt-aarch64/kem-05/tools/Makefile LEVEL=128 PARENT_RUNTIME_AUTHORIZED=1 check
make -f vendor/ngcc-opt-aarch64/kem-05/tools/Makefile LEVEL=256 PARENT_RUNTIME_AUTHORIZED=1 check
make -f vendor/ngcc-opt-aarch64/kem-05/tools/Makefile LEVEL=512 PARENT_RUNTIME_AUTHORIZED=1 check
```

Makefile 默认串行，使用与父构建器一致的核心参数 `-O2 -std=gnu11 -fwrapv
-fno-strict-aliasing -march=armv8.4-a+crypto+sha3`，默认 OpenSSL 路径
`/opt/homebrew/opt/openssl@3`。产物仅在本候选 cache 的 `runtime/<level>`。
`extended` 额外枚举全部 r 个旋转偏移；默认检查所有 64 位移位余数、
首尾回卷边界与中间偏移。512 档完整枚举的系数 oracle 成本较高。

`kat.sha256` 的三档严格摘要保持原样。原生工具只执行正确性验证，
性能采样使用正式模块与独立计时驱动。

| 实例 | KeyGen 均值 ms | Encaps 均值 ms | Decaps 均值 ms | 总均值 ms | 参考端到端保守倍率 | 前驱端到端保守倍率 |
|---|---:|---:|---:|---:|---:|---:|
| BIKE_v2_128 | 2.403219 | 0.046711 | 7.672494 | 10.122424 | 25.892592× | 25.715683× |
| BIKE_v2_256 | 26.159794 | 0.177478 | 35.988871 | 62.326143 | 48.117518× | 48.114454× |
| BIKE_v2_512 | 367.750589 | 1.064285 | 274.728302 | 643.543176 | 62.450872× | 62.383680× |

耗时取参考对照确认轮的 90 样本算术均值。倍率按项目既有定义取端到端
中位数之比，并分别取正式轮与确认轮的较小值。三档均达到 3.5× campaign
目标，同时在两次已发布前驱对照中取得正增益。各操作的结果独立保留在完整表内。

证据位于本机 cache 的 `round2-resume/bike-parent/`：`archive-c01r02`
完整保存源码、前驱备份、正式模块、三方完整 KAT、四轮原始数据、
数学/ABI/页面/协议/指令门禁及编译器、SDK、OpenSSL 身份。全部 32,286
归档成员已回读并核对 SHA-256，归档 SHA-256 为
`540aed5b8ea13b59d585e8c99501e13d724818e1d99400967eaddb2a387c8c23`。
关联目录中三个无关 kem-40 缺失链接的状态单独记录。

`pins.sha256` 与 `FROZEN.md` 保存验证前冻结内容；其中 README 的原始摘要
对应归档中的旧文档。当前 README 的摘要独立记入 `final-install-c01.json`，
最终文档、表格、更新前表格备份及安装回执保存在 `final-annex-c01`。

## 历史

已发布覆盖层来源提交为 `d85a9f4`。此前 37 次局部工具操作已准备
poly/ntl/glue 与五份 oracle/ABI/协议工具，但未冻结。接续保留这些内容，
补真实接口链接、独立 OpenSSL 回退检查、SM3 ABI/page 检查、次数缓存、
父任务 Makefile、来源说明与 pins。旧覆盖层及 reference 备份继续保留
在本候选 cache 的 `backup`；接续时 reference 与备份静态比较无差异。
