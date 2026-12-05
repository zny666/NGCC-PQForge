# 早期 Checkpoint

- 冻结 HEAD: `4f156b94f28e084ef9743221d6cebae42c5f70f2`。
- 范围: 仅 sign-05 / sm4th_em_d2_128f_loose，主树未修改。
- r07 合约、baseline、assignment 已读取并复制；r06 完整规则已读取并复制。
- 源码哈希与 baseline 一致，git archive 隔离副本已建立。
- 普通 reference O2 CMake build + real install 成功，安装库字节完全一致。
- runner 源码和二进制已冻结，正式测量尚未开始。
- 首次采样窗口只覆盖动态加载，保留原始文件但不作为算术热点依据。
- 固定延迟的第二次 3 秒采样栈顶: bf8_inv_sm4 1800，sm4_affine_byte 492，sm4_compute_sbox 9，rotl32_u 7。计数是采样栈顶命中，非全流程精确占比。
- 算术方向: 仅优化 bf8_inv_sm4 的固定求逆链，GF(2^8) 多项式 0x1f5，保持零映射及全部 256 字节输入域。计划一个标量 AArch64 .S 方案，不使用 AES/PMULL/SHA。
- 所有 native 子进程使用现有共享 four-worker-budget，最高四个，构建 jobs=1、maththreads=1。采样 runner 与 sample 各占一个已有槽位；未轮询活跃进程或日志，未申请独占复测或新预算。
- 下一步: 窄内核、独立穷举数学 oracle、完整 KAT/API/DRNG/失败与 guard 验证、正式 30x3 配对一次、完整闭包与证据封存，父级独立审核发布。
