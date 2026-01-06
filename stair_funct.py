import numpy as np

def step(x):
    return x>0

x=np.random.uniform(-10,10,1000)
y=step(x)

import matplotlib.pyplot as plt

plt.plot(x,y,'b.')
plt.show()