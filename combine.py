import numpy as np

def sigmoid(x1):
    return 1/(1+np.exp(-x1))

def ReLU(x2):
    return x2*(x2>0)

def step(x3):
    return x3>0

# 데이터 생성
x = np.random.uniform(-10, 10, 1000)

y_sig = sigmoid(x)
y_relu = ReLU(x)
y_step = step(x)
import matplotlib.pyplot as plt

# ---- 하나의 Figure에 3개의 subplot ----
plt.figure(figsize=(12, 8))

# Sigmoid
plt.subplot(3, 1, 1)
plt.plot(x, y_sig, 'r.')
plt.title("Sigmoid Function")
plt.grid(True)

# ReLU
plt.subplot(3, 1, 2)
plt.plot(x, y_relu, 'g.')
plt.title("ReLU Function")
plt.grid(True)

# Step
plt.subplot(3, 1, 3)
plt.plot(x, y_step, 'b.')
plt.title("Step Function")
plt.grid(True)

plt.tight_layout()
plt.show()


