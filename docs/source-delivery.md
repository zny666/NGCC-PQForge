# 修复源码交付

本次将算法源码直接纳入 PQForge。用户克隆仓库并安装系统依赖后，按照 [构建说明](build.md) 编译与调用，无需再下载算法仓库或手动应用修复脚本。

`vendor/ngcc/` 保存 119 个候选、589 个模块对应的 542 组实际源码配置，包含修复代码、逐参数 Makefile、公共接口、作者声明、预计算表与冻结 KAT 摘要。Scloud+ 和 Frost 的集成适配代码归入各候选的 `pqforge/`；优化源码按目标归入 `vendor/ngcc-opt-x86_64/` 和 `vendor/ngcc-opt-aarch64/`，RVA23 目标目录预留。

首次源码交付的检查记录如下：

- 首次交付的 NGCC 26,525 个输入、Scloud+ 112 个输入、Frost 256 个输入，逐文件 SHA-256 匹配来源清单。
- 所有清单输入均可纳入 Git；没有达到 100 MB 的单个文件，也没有识别出的编译程序或库。原提交包中两个无扩展名的编译程序已剔除，识别规则已有回归检查。
- 源码快照工具回归 1 项、NGCC 工具回归 7 项通过；补充无扩展名编译程序识别后，源码导出专项回归 2 项通过。

当前来源提交与分发文件摘要见基线及两个已实现优化目录的 `upstream.json`。逐文件去重与迁移见 `vendor/source-layout.json`，原算法计算源码字节保持一致。NGCC 各参数的原始来源见 `pqforge-source-promotion.json`；此前测量模块的摘要见 `validated-modules.json`，这些摘要记录历史测量对象。`tests/results/source-delivery.json` 保留首次交付验收时的目录身份。

目录整理后的 AArch64 框架 CTest 14/14、纯标量且关闭 Frost 的配置 5/5、Python 工具回归 40/40 通过；Scloud+ 与 Frost 的 25 个参考模块重新编译通过，两候选的选定原生参考流程及 Aigis 上下文回归通过。构建拒绝将 x86_64 优化快照用于 AArch64 目标。当前验收见 [目录整理验证记录](../tests/results/source-layout-validation.json)。

额外把多线程上下文测试用于原始 Frost-128 参考模块时，macOS 默认工作线程栈触发保护异常：其完整矩阵栈数组需要 512 KiB，超过该线程可用栈。该参考代码保持迁移前字节；集成后端已有逐行矩阵配置，其原生与 Provider 多线程回归通过。这项原始参考模块的限制单独记录。

UVW 的三个当前修正版源码已包含，记录在 `pending-source-revisions.json`。其完整三模式验收待完成，遗留后台任务已停止。四个官方 Phoenix 宽输出参数保留明确受限行为，四个独立实验实例保持独立名称。

首次干净检出重建得到 582 个模块，BAG-Piglet、BIKE 两个候选因源码导出误排除作者的嵌套 `kat/` 目录而失败。这些目录包含必需的 API C/H 文件，已按精确来源摘要恢复 17 个文件，来源见 `vendor/ngcc/source-input-restoration.json`。导出规则现保留嵌套的作者 `kat/`，仅在候选根目录排除生成的 `kat/`；相关专项回归 3 项通过。

119 个候选的 589 个模块全部编译通过。干净检出上的框架回归 15/15 通过；安装后的 CLI 加载全部 589 个模块，六组选定流程与独立 C 消费程序通过。结果摘要见 [源码交付验收记录](../tests/results/source-delivery.json)。

上述检查确认源码可构建、框架兼容性和安装调用行为，UVW 的完整三模式验收仍单独记录。既有集成包的验证范围见 [NGCC 接入说明](ngcc.md) 与逐参数验证总表。性能采集范围及绑核要求见 [性能采集口径](performance-collection.md)。
