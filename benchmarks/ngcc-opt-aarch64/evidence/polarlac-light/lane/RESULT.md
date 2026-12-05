# POLARLAC-Light: HOLD

冻结基线：`fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73`。仅 kem-30 / POLARLAC-Light，缓存内隔离工作。
一个小方案：真实 AArch64 NEON `.S` 原地 NTT/INTT butterfly。
pointwise/base_mul、共轭 NTT、采样、FFT 拒绝、SM3、DRNG、KEM/PKE 全部保持参考字节。
每次 inverse 差值先截断 int16；Montgomery 输出及 butterfly 加减保持 int16 wrap。
调用域：256 个系数，Q=257，QINV=-255；helper 两半不重叠，公开转换原地执行。
私钥反序列化可提供任意 int16 输入，oracle 覆盖该域而不依赖小系数假设。

## 正确性

两侧各生成 100 条完整 KAT，568590 字节文件完全相同。退出 2 为 NOKAT，
未比较官方向量。30 条完整 pk/sk/ct/ss 及 165 字节 DRNG 状态精确一致；
60 次交叉解封装，646 个密文/私钥变异案例，25 个 NULL/长度失败案例通过。
失败后 64 字节 DRNG 输出及状态一致；输入不变、输出 canary 与 0..15 字节偏移检查通过。
变异密文保持返回 0 的 implicit rejection 行为。
独立整数商/模运算及数学生成根表 oracle：8192 个完整转换、294912 个 butterfly 案例，
ASan+UBSan 跑过相同案例。汇编未插桩；未运行完整 KEM C API sanitizer。
ABI 每侧 2000 调用检查 x19-x29、d8-d15 低 64 位及 SP；汇编 leaf 无栈、无 x18。

## 正式测量

固定 runner，原 48 字节 sample-index seed，56 字节消息，每侧 3 批 x 30 条样本。
配对顺序 ref/candidate、candidate/ref、ref/candidate；仅一次正式序列。
E2E 是逐样本实际 keygen+encaps+decaps wall/CPU 耗时之和。
Wall 均值/中位数 reduction：-2.906213% / -0.705888%。
CPU 均值/中位数 reduction：-2.398990% / 0.000000%。
未达到 wall 两项 >=1% 且 CPU 两项 >0，结论 HOLD，无调参、无剔除、无独占复测。
公开 checksum 已与 30 条完整输出记录绑定，秘密输出由直接 API/KAT 比较验证。

## 封存

普通 O2 reference builder、真实 CMake install 与安装库字节一致证据已保留；
candidate 使用未修改的 tools/arm_optimization.py build，jobs=1。
source-manifest.json 含选择源码、依赖闭包/SDK 头快照、工具/外部库身份及实际编译链接参数。
proof-manifest.json、FINAL-BINDING.json 绑定结果、源码 patch 与全部证据；
commands.json 索引实际命令、退出码及完整输出，raw/ 保存全部正式样本、完整 API 与 KAT。
主仓库、参考源码和工具均未由本 lane 改动；父级发布新 HEAD 不改变本轮冻结基线。
仅父级审核/发布，本 lane 未提交、推送。
