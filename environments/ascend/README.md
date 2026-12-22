# 昇腾 950 环境

确认分配的卡后，用 npu-smi info 核对设备。记录驱动、固件、CANN、Python、PyTorch 和 torch_npu 版本。先验证单卡张量运算，再开展双卡通信。
