import torch
import gym
import numpy as np

print("✅ PyTorch 版本:", torch.__version__)
print("✅ Gym 版本:", gym.__version__)

# 简单张量测试
x = torch.rand(3, 3)
print("示例张量:\n", x)

# Gym 环境测试
env = gym.make("CartPole-v1")
obs, info = env.reset()
print("初始观测:", obs)
env.close()

print("🎉 环境安装成功，可以开始编写项目代码！")
