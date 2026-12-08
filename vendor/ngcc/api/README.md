# NGCC 统一 KAT 测试框架

[English](<README-en.md>)

每个候选目录（`sign-NN`、`kem-NN`、`kex-NN`、`hash-NN`）都有 `Makefile`，将**参考实现**每个参数集构建为共享库 `lib/lib<Instance>.so`；`bin/ngcc_kat` 加载此类库，输出元数据块并复现官方 KAT 文件。

```
make -C api harness              # builds bin/ngcc_kat
make -C kex-07 -j8               # builds kex-07/lib/lib*.so
make -C kex-07 -j8 test          # runs the harness on each lib, results/summary.tsv
bin/ngcc_kat kex-07/lib/libNEV_AKE_512_769.so --meta-only
make -j16 all test               # everything, from the repository root
make manifest                    # hash the reference KATs into <candidate>/kat.sha256
make clean                       # remove every build output and the harness
```

## KAT 清单（kat.sha256）

参考 KAT 文件合计 11 GB，不存入 git。每个候选改用 `kat.sha256` 清单，每个参考文件一行：

```
<sha256 hex> <strict|nolen>[:records] Aigis-enc1/KAT_KEM_Aigis-enc1.txt
```

名称为 `<make label>/<reference file name>`，因此 KAT 文件同名但位于不同目录的实例（如两个哈希后端）拥有独立条目。摘要针对文件规范形式计算：去除 CR 和行尾空白，删除空行，以 `\n` 连接各行。`nolen` 模式还删除全部 `X_Len = ...` 行；对于模板模式生成的参考文件（`OUTPUT_BLANK_TEST_VECTORS 1`，`_Len` 值为空）自动选择该模式。清单存在时，`make test` 传入 `--kat-sha kat.sha256`，框架将生成内容的摘要与清单比较，因此新克隆无需参考文件即可验证每个候选。长哈希向量（`KAT_2_33`、`KAT_Loop`）也有条目，`--full`/`--loop` 运行同样按哈希验证。在候选目录运行 `make manifest`（需已有 Test_Vectors），或在根目录运行 `make manifest`，可重新生成。

## 仓库布局与 git 跟踪内容

```
<id>/                 one folder per candidate (sign-NN, kem-NN, kex-NN, hash-NN),
                      holding the included reference sources, our Makefile,
                      kat.sha256 and (where needed) patches/
orig/<id>/orig.zip    optional original archive fetched by ../download.sh (untracked)
api/                  harness sources, link headers, generic make rules
bin/ngcc_kat          the harness binary (built, untracked)
tools/                reproducers for the reported defects (see tools/README.md)
```

精选参考源码树和框架文件被跟踪。原始归档、库、构建输出及结果被忽略（见 `../.gitignore`）。

## 文件

| 文件 | 用途 |
|---|---|
| `api/link_common.h` | `ngcc_meta_common_t` 元数据块头、类型枚举、`ngcc_meta()`/`ngcc_seed()` 原型 |
| `api/link_kem.h` `link_sig.h` `link_kex.h` `link_hash.h` | 各类型元数据结构（大小单位为字节）、函数指针表及官方符号名 |
| `api/link_shim.c` | 编译到每个库中：定义 `drng_algorithm`、`ngcc_meta()`、`ngcc_seed()`、`ngcc_random()` |
| `api/link_exports.map` | 链接器版本脚本：仅导出官方 API、DRNG 和 `ngcc_*` 符号 |
| `api/link_rules.mk` + `link_finish.mk` | 每个候选 Makefile 包含的通用 make 规则 |
| `api/drng.c` `auxfunc.c` | 官方 ICCS DRNG 及辅助哈希函数，在实例目录没有副本时使用 |
| `api/ngcc_kat.c` | 主测试框架 |

## 元数据块

`ngcc_meta()` 返回结构指针；结构以 `ngcc_meta_common_t` 开头（魔数、ABI、类型、候选编号、算法、实例、变体、源码目录、编译器、标志），后接各类型专属大小：

- kem：`pk_len sk_len ct_len ss_len`
- sig：`pk_len sk_len sn_len`
- kex：`passes pk_len sk_len sta_len stb_len ss_len total_msg_len`
- hash：`digest_bits digest_len`

大小来自实现自身通过 `*_get_*_len_bytes()` 函数声明的值（哈希使用 `DIGEST_BIT_LENGTH`）。

## 测试框架

`ngcc_kat [--out-dir D] [--kat-dir D] [--kat-sha F] [--write-manifest F] [--kat-name N] [--count N] [--loop] [--full] [--timeout S] [--mem-limit MB] [--meta-only] [--quiet] lib.so`

严格重放官方 `KAT_KEM.c` / `KAT_SIG.c` / `KAT_KEX.c` / `KAT_CryptHash.c` 驱动（相同种子安排和文本格式），逐行比较提交的 `KAT_<TYPE>_<instance>.txt`，忽略 CR/LF 差异。交给候选的每个缓冲区两侧各有 64 个保护字节；超出声明长度的写入报告为 `OVERFLOW`。签名还检查翻转消息一比特后是否拒绝。哈希默认运行 `KAT_2_12` 和 `KAT_2_23`；`--loop` 增加一百万次迭代循环（参考代码需数分钟），`--full` 增加 2^33 比特消息（1 GiB）。

标准输出最后一行始终为 `RESULT <id> <instance> <STATUS> [detail]`，STATUS 为 PASS、MISMATCH、NOKAT、CRYPTOFAIL、OVERFLOW、LOADFAIL、TIMEOUT、CRASH 之一；退出码为其在列表中的索引。

## 编写候选 Makefile

```make
NGCC_ID   := kem-01
NGCC_TYPE := kem                # kem | sig | kex | hash
NGCC_ALG  := Aigis-Enc+
include ../api/link_rules.mk

REF := Implementations/Reference_Implementation
NGCC_KAT_DIR := Test_Vectors    # dir holding KAT_KEM_<instance>.txt

# defaults: every *.c *.cpp *.S directly in the dir, minus driver/benchmark
# files (KAT_*, main*, test*, bench*, speed*, cpucycles*, ...); api/drng.c and
# api/auxfunc.c are added when the dir has no own copy
$(eval $(call ngcc_instance,CHAMP-512,$(REF)/CHAMP-512))

# overrides go BEFORE the ngcc_instance call for that label
SRCS_Aigis-enc1 := cbd.c ... kat_test/KEM_AlgorithmInstance.c kat_test/drng.c kat_test/rng.c
INC_Aigis-enc1  := -Isrc/Aigis-enc1/kat_test
DEFS_Aigis-enc1 := -DPARAMS=1 -DUSE_NICCS_API
SHIMDEFS_Aigis-enc1 := -DNGCC_INSTANCE_HEADER='"kat_test/KEM_AlgorithmInstance.h"'
$(eval $(call ngcc_instance,Aigis-enc1,$(REF)/Aigis-Enc+-I))

include ../api/link_finish.mk
```

全部覆盖项：`SRCS_ INC_ DEFS_ CFLAGS_ CXXFLAGS_ LDLIBS_ SHIMDEFS_ NOAUX_
NODRNG_ KATDIR_ KATNAME_ TESTFLAGS_`（见 `link_rules.mk` 文件头）。很慢的参考代码可设置 `TESTFLAGS_<label> := --count 3`；`make manifest` 随后记录前 3 条记录摘要（`strict:3`），`make test` 精确验证此前缀。`SRCS_` 源码路径相对于 `src/<label>`，后者是实例目录符号链接，因此含空格目录名不成问题。`SHIMDEFS_` 选项：头文件不定义 `ALGORITHM_INSTANCE` 时用 `-DNGCC_INSTANCE="name"`；头文件不名为 `<TYPE>_AlgorithmInstance.h` 时用 `-DNGCC_INSTANCE_HEADER='"x.h"'`；哈希无 `DIGEST_BIT_LENGTH` 时用 `-DNGCC_DIGEST_BITS=N`；候选自身定义 `drng_algorithm` 时用 `-DNGCC_NO_DRNG`。

每个候选 Makefile 遵循的规则：

1. 仅从源码构建。不得链接随包 `.o`/`.a`/`.so`，不得运行随包二进制，不得调用候选自身 Makefile、CMake、meson 或脚本。仅阅读它们以获得源码列表和定义。
2. 仅使用参考实现；每个参数集一个库。给每个实例明确标签，使 `lib<label>.so` 无歧义。
3. 随机性必须来自 `drng_algorithm`。候选若有读取 `/dev/urandom` 的 `randombytes.c` 和包装 DRNG 的 `rng.c`，使用后者。配置错误通常表现为 KAT `MISMATCH`。
4. 不编辑提交文件。源码需要修复时，将修补副本放入 `<candidate>/patches/`，从 `SRCS_` 以 `../../patches/...` 引用（路径相对于 `src/<label>`），并在 Makefile 说明原因。
5. 在 `LDLIBS_` 中记录外部库（`-lgmp`、`-lcrypto`）。
