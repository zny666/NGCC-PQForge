# sign-02 / BiT-128：PROMOTE

冻结 HEAD：`fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73`。一个 NEON butterfly 小方案，一次正式配对序列，两侧各 90 样本。

| E2E | wall | process CPU |
|---|---:|---:|
| mean 降幅 | 3.093235% | 2.895670% |
| median 降幅 | 3.381550% | 2.493075% |

E2E 为逐样本完整 keygen、sign、verify 实测之和。56 字节消息、原 48 字节 sample-index 种子。
晋级门槛：wall mean 和 median 均至少 1%，CPU mean 和 median 均正收益。

正确性：两侧 100 条生成 KAT 的完整文件一致（各 994284 字节）；12 组完整直接 API，48 次交叉验签，240 个失败场景及失败后 DRNG 状态/后续输出，256 组完整 NTT 对照通过。独立模算术 oracle 检查 57146640 lanes，覆盖全部 7681 个 twiddle、合法层界、护栏及两字节对齐。

Sanitizer：完整 C API 的 ASan/UBSan 通过；仅冻结 DRNG 对象豁免 shift 检查。首次全检查在参考 drng.c:90 报 shift exponent 32，完整诊断及退出 -6 保留。汇编和系统库未插桩。生成 KAT 工具返回 NOKAT/2，未声称已对照官方向量。

构建：参考采用普通项目 O2 CMake 构建及真实 install，安装库与构建库哈希一致；候选使用未修改 arm_optimization.py、O2、jobs=1。正式 runner 源码及二进制均预先绑定。原参考 make 隐藏的编译命令以后续 dry-run 留存。库、反汇编、编译配方、SDK/工具/外部依赖与源码闭包见 raw/source/manifests。

父级独立审核发布。本任务未修改主仓库、未提交或推送；正式样本完成后未复测。
