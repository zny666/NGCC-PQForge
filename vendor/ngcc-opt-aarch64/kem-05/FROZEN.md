# FROZEN

[English](FROZEN-en.md)

冻结类型：SOURCE_CANDIDATE / STRICT_STATIC / PARENT_RUNTIME_PENDING。
候选：kem-05，BIKE_v2_128 / BIKE_v2_256 / BIKE_v2_512。
接续：arun_6b130a9a6c2866494c48ef02，用户明确解除 TIMING HOLD。

源码与运行入口见 `README.md`。`pins.sha256` 从仓库根校验，覆盖本候选全部
文件（摘要文件自身除外）、reference 全树、实际使用的共享 SM3 包含闭包，
以及父构建器、候选 Makefile 与 KAT 摘要。备份独立 pins 保存在本候选 cache。

本轮仅执行局部文件读取、静态差分、源码编辑及 SHA-256 摘要生成/核对。
编译、测试、oracle 运行、KAT、计时、Python、commit、push、CSV 回写均为零。
父任务完成正式集成构建、数学/ABI/page/protocol oracle 与完整 KAT 后，
自行记录运行环境、编译器/依赖身份和结果，再决定是否接受或计时。

冻结后本子任务结束，不启动后台任务、不主动进入 runtime、不修改其他算法
或父 cache。待验证事项明确保留，不能将此标记用作运行验证通过的凭据。
