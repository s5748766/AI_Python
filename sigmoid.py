import numpy as np

def sigmoid(x):
    return 1/(1+np.exp(-x))

x=np.random.uniform(-10,10,1000)
y=sigmoid(x)

import matplotlib.pyplot as plt

plt.plot(x,y,'r.')
plt.show()