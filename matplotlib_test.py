import numpy as np
import matplotlib.pyplot as plt

fig = plt.figure(figsize = (8, 8)) 
ax = fig.add_subplot(projection='3d')
ax.set_title("wbE", size = 20)
 
ax.set_xlabel("w", size = 14)
ax.set_ylabel("b", size = 14) 
ax.set_zlabel("E", size = 14) 

x=2
yT=10
 
w = np.random.uniform(-200, 200, 10000)
b = np.random.uniform(-200, 200, 10000)
 
y=x*w+b
E=(y-yT)**2/2
 
ax.plot(w, b, E, 'g.')
plt.show()
