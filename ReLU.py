import numpy as np

def ReLU(x):
    return x*(x>0)

x=np.random.uniform(-10,10,1000)
y=ReLU(x)

import matplotlib.pyplot as plt

plt.plot(x,y,'g.')
plt.show()
