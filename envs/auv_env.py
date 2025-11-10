# envs/auv_env.py
import gym
import numpy as np

class AUVEnv(gym.Env):
    def __init__(self):
        self.state = np.zeros(3)
    def reset(self):
        self.state = np.random.rand(3)
        return self.state, {}
    def step(self, action):
        reward = -np.linalg.norm(action)
        self.state += np.random.randn(3)*0.1
        done = False
        return self.state, reward, done, False, {}
