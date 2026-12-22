# 昇腾训练工程学习路线

每周暂按 10～12 小时安排。以验收结果调整节奏。第 1～4 月打基础，第 5～8 月围绕同一小模型做优化和扩展，第 9 月完成综合项目。

| 月份 | 章节 | 验收目标 |
| --- | --- | --- |
| 1 | [Python 基础](01-python/README.md) | 用函数和字典统计 UTF-8 文本字符频次，处理空文件和错误路径 |
| 1 | [Linux 与 Git](02-linux/README.md) | 通过 SSH 登录，创建虚拟环境，重定向日志并定位自己的进程 |
| 1 | [数学与 NumPy](03-math/README.md) | 用矩阵运算实现线性回归，用有限差分检查梯度 |
| 2 | [深度学习](04-deep-learning/README.md) | 画出两层神经网络的计算图，解释损失和反向传播 |
| 2 | [PyTorch 训练](05-pytorch/README.md) | 独立写训练循环，在小批次上过拟合，保存并恢复训练 |
| 3 | [Transformer](06-transformer/README.md) | 手写因果注意力，标注 Q、K、V 形状并验证未来位置被屏蔽 |
| 3 | [小型语言模型](07-mini-llama/README.md) | 实现带 RoPE、RMSNorm 和 SwiGLU 的小模型，记录训练与验证损失 |
| 4 | [昇腾环境与迁移](08-ascend/README.md) | 核对驱动、CANN、torch_npu 版本，用相同输入对照 CPU 和 NPU 输出 |
| 4 | [Docker](09-docker/README.md) | 理解镜像、容器和挂载，在允许的环境中复现训练依赖 |
| 5 | [单卡优化](10-training-optimization/README.md) | 逐项测试混合精度、梯度累积和激活重计算，记录吞吐与峰值内存 |
| 6 | [集合通信](11-hccl/README.md) | 用双卡验证 AllReduce 求和结果，测量不同消息大小下的通信时间 |
| 6 | [分布式训练](12-distributed/README.md) | 验证 DDP 数据分片与梯度同步，对比单卡和多卡吞吐，研究 FSDP 状态分片 |
| 7 | [混合并行](13-parallelism/README.md) | 比较数据、张量、流水线、上下文和专家并行，画出 8 卡分组与通信路径 |
| 8 | [训练框架](14-mindspeed/README.md) | 跟踪 Megatron-LM 与 MindSpeed 的训练入口、进程组初始化及一次参数更新 |
| 8 | [算子开发](15-ascend-c/README.md) | 补 C++ 基础，实现向量加法算子，与参考输出对比并分析耗时 |
| 9 | [综合项目](16-project/README.md) | 整理昇腾 1、2、4、8 卡基准、恢复实验、瓶颈证据和优化报告 |
