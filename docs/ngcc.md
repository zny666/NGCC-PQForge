NGCC 参考实现接入
================

本轮按 2026-12-02 官网展示的全部 119 项候选开展修复：KEM 41、签名 34、密钥交换 9、哈希 35。官网公钥名单共 9 页、84 项，哈希名单共 4 页、35 项，仍列有 Tins；本轮未找到明确撤稿标记或批量撤稿公告。候选范围采用官网列表，社区目录中的撤回标记保留为历史来源信息。Tins（sign-29）已补入编译与修复流程，三个参数的正常流程、原始 KAT 与针对性异常输入检查通过。完整逐项来源、检查日期和固定提交见 `metadata/ngcc/candidates.json`。当前 585 个 ARM64 官方模块全部编译通过，另有四个独立实验实例；589 个模块摘要和框架加载检查通过，120 个修复模块有完整三模式收据。当前 KAT 已通过 582 个模块，四个官方 Phoenix 宽输出参数单列受限，三个 UVW 修正版仍在完成验证。当前逐参数总表为 `metadata/ngcc/remediation-stage4-verification.tsv`，历史验证总表保留其原测量范围。

此前依据公开讨论完成的参考代码修订覆盖 24 个候选、131 个重建模块，全部通过正常流程，详细改动及当时的独立 KAT 状态见 `docs/ngcc-forum-adaptation-20261202.md`。当前包为 `/Users/bytedance/Library/Caches/pqforge/ngcc-arm-stage4-local-kat-integrated-modules`，后续修复和本地 KAT 依据见 `docs/ngcc-remediation-stage4-20261202.md` 与 `docs/ngcc-kat-policy.md`。

实现使用外部 `ngcc-harness` 的参考源码和逐参数构建规则，固定提交 `455fed5b6879ad7d5e2dbc4af68b73dc0ca5d999`。PQForge 自己提供 C 库接口、模块加载、随机状态隔离、命令入口、批量构建与验证工具。上游源码和编译产物放在外部目录，版本库保留适配代码与证据清单。本轮采用参考实现和常规 `-O2`，没有开发新的 SIMD 或密码内核优化。

**构建**

需要 C/C++ 编译器、make、CMake、OpenSSL 3、GMP。Linux 上 CTL 还需要 GCC 的 `libquadmath`。macOS/Apple Clang 的 CTL 适配已采用 IEEE binary128 软件浮点实现；macOS 的 `long double` 精度不足，不能直接替换上游四倍精度类型。

```sh
git clone https://github.com/ngcc-dev/ngcc-harness.git /path/to/ngcc
git -C /path/to/ngcc checkout 455fed5b6879ad7d5e2dbc4af68b73dc0ca5d999
python3 tools/patch_ngcc.py --source /path/to/ngcc \
  --ledger /path/to/results/repairs.json --functional
python3 tools/build_ngcc.py --source /path/to/ngcc \
  --output /path/to/results/build --rebuild
cmake -S . -B /path/to/pqforge-build -DCMAKE_BUILD_TYPE=Release \
  -DPQFORGE_SCLOUD_SOURCE=/path/to/pinned-scloud \
  -DPQFORGE_NGCC_SOURCE=/path/to/ngcc
cmake --build /path/to/pqforge-build --parallel 4
```

`PQFORGE_SCLOUD_SOURCE` 沿用原有固定版本，见 `docs/build.md`。`PQFORGE_NGCC_SOURCE` 启用四类参考接口；原有 Scloud+/Frost API 与 OpenSSL Provider 继续工作。新候选目前通过 `pqf_ngcc_*` 接口调用，OpenSSL Provider 尚未注册全部新候选。

`build_ngcc.py` 构建所有纳入候选的参数模块，逐项保存完整日志、退出码、模块路径、架构和编译选项。`--only kem-01 sign-01` 可用于局部复测。修改编译选项或兼容头后使用 `--rebuild`，避免 make 复用旧对象。构建和测试默认持续运行；官方 KAT 驱动由批量测试工具传入 `--timeout 0`。

**接口与命令**

公共头为 `include/pqforge/ngcc.h`。`pqf_ngcc_open` 加载一个可信的本地参考模块，`pqf_ngcc_info` 返回类型、候选 ID、参数名和缓冲区尺寸。KEM 提供 keygen/encaps/decaps；签名提供 keygen/sign/verify；哈希提供按比特长度计算的 hash；KEX 提供双方初始化、逐轮产生消息和双方导出秘密。

```sh
/path/to/pqforge-build/pqforge ngcc list /path/to/ngcc
/path/to/pqforge-build/pqforge ngcc info /path/to/ngcc/kem-01/lib/libAigis-enc1.so
/path/to/pqforge-build/pqforge ngcc test /path/to/ngcc/kem-01/lib/libAigis-enc1.so
```

`pqforge-ngcc` 同时提供相同入口。`list` 读取实际存在且可加载的模块。`test` 使用 PQForge C API 执行正常流程：KEM 比较双方共享秘密，签名完成签名/验签并检查修改消息后的拒绝，KEX 完成所有轮次并比较双方秘密，哈希检查重复输入一致及改变输入后摘要变化。

`PQF_BUFFER.capacity` 是已分配容量，`length` 是输入或实际输出长度。KEX 的公私钥元数据表示双方最大长度，实际一方可能返回较短密钥或零长度；后续调用保留该方的实际长度。消息/状态由调用者持有。哈希消息长度按 bit 指定，其缓冲区至少包含向上取整后的字节数。

每个模块句柄持有独立的官方 DRNG 状态，初始化从调用者随机回调或系统 RNG 获得种子。`pqf_ngcc_seed` 允许显式设置 KAT 种子。参考调用在全局锁内恢复并保存该句柄的状态，保护上游额外的可变全局数据。四线程测试验证多个句柄不会互相覆盖随机序列。关闭句柄清理其随机状态；调用者须在释放输出秘密前调用 `pqf_cleanse`，并在所有使用结束后关闭句柄。

**验证与修复记录**

当前 ARM64 框架回归 15/15，安装后的 CLI 加载全部 589 个模块，KEM、签名、密钥交换和三组哈希流程及独立 C 消费程序验证通过。当前逐参数结果包含 119 个候选，修正版 UVW 的长时测试收齐后执行最终完成门禁。此前 118 候选快照覆盖 ARM 117 个、CTL 在 Linux x86 虚拟机中通过，安装包为 579 个模块；x86 框架以 128 级标量配置执行既有回归 5/5。这些旧快照结果继续保留。

当前逐候选、逐参数结果见 `metadata/ngcc/remediation-stage4-verification.json`，可导入表格的汇总见 `remediation-stage4-verification.tsv`；`verification.json`/`verification.tsv` 为历史快照。正常流程 PASS 的判据含共享秘密一致、签名验签及修改消息拒绝、密钥交换双方结果一致或哈希基本一致性检查。KAT 区分发布记录与本地修复记录，批量验证的未完成项保留为缺项。

```sh
python3 tools/test_ngcc.py --source /path/to/ngcc \
  --build-report /path/to/results/build/build.json \
  --runner /path/to/pqforge-build/pqforge-ngcc \
  --output /path/to/results/native --mode native
python3 tools/test_ngcc.py --source /path/to/ngcc \
  --build-report /path/to/results/build/build.json \
  --runner /path/to/pqforge-build/pqforge-ngcc \
  --output /path/to/results/kat --mode kat
ctest --test-dir /path/to/pqforge-build --output-on-failure
```

正常流程和官方 KAT 分别记录。KAT 采用候选自己的名称、清单标签与测试配置；清单摘要通过说明生成的测试文本与该固定清单一致。原始参考文件或清单本身有问题时保留具体差异。签名负例失败也单独保留日志，不能据此把算法删除出候选清单。

兼容修复覆盖 ARM 平台选择、x86 计时/位扫描、无实际使用的 x86 头文件、Linux 专用头及安全清零函数。功能修复目前包括 MORNING-ATLAS 的独立签名长度与越界消息复制，以及 UVW 接口未返回实际验签结果。修复由 `patch_ngcc.py` 明确执行并记录哈希；MORNING-ATLAS 的修正结果会与原提交中错误长度的测试文本存在差异。

原始基线中的失败包括 Phoenix-SM3 的 384/512 参数、SQIsign2D² 的八组非压缩参数，以及部分 UVW 参数。SQIsign2D² 在本轮修订后，16 个模块均通过正常流程与原始 KAT，并通过追加的异常输入检查。Phoenix 和 UVW 继续保留原有逐项结果。原始集成快照与修订后的结果分别记录。

`archive_ngcc_evidence.py` 将构建记录、修复账本和完整日志的 SHA-256 写入证据文件。完整编译/测试日志留在本机外部缓存目录；仓库保存轻量清单和结果，避免纳入大体积源码与二进制。

**部署**

```sh
python3 tools/package_ngcc.py \
  --build-reports /path/to/results/build/build.json \
  --output /path/to/ngcc-modules
cmake --install /path/to/pqforge-build --prefix /path/to/install
/path/to/install/bin/pqforge ngcc list /path/to/ngcc-modules
```

参数模块包保存候选目录结构与 `modules.json`，包含每个二进制的 SHA-256，按架构分包。若经过局部重建，可以按旧→新顺序传入多个 `--build-reports`；同一候选使用最后一次记录。共享库仍依赖对应平台的系统运行库、OpenSSL/GMP；源代码许可须在对外分发算法二进制前逐项核对。
