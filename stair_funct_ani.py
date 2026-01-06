import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots()
ax.set_xlim(-10, 10)
ax.set_ylim(-0.1, 1.1)

data=np.random.uniform(-10,10,1000)
x, y = [], []
line, = plt.plot([], [], 'b.')

def step(x):
    return x>0

def update(frame):
    x.append(frame)
    y.append(step(frame))
    line.set_data(x, y)

ani=FuncAnimation(fig, update, frames=data, interval=20)
plt.show()
