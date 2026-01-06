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
 
w = np.random.uniform(2, 7, 10000)
b = np.random.uniform(0, 4, 10000)
 
y=x*w+b
E=(y-yT)**2/2
 
ax.plot(w, b, E, 'g.')
x = 2
w = 6
b = 3
yT = 10
lr  = 0.01
 
wbEs = []
EPOCHS = 200
 
for epoch in range(EPOCHS):
    y = x*w + 1*b 
    E = (y - yT)**2 / 2 
    yE = y - yT 
    wE = yE*x 
    bE = yE*1 
    w -= lr*wE 
    b -= lr*bE
 
    wbEs.append(np.array([w,b,E]))

data = np.array(wbEs).T
line, = ax.plot([],[],[],'r.')
 
def animate(epoch, data, line):
    print(epoch, data[2, epoch])
    line.set_data(data[:2, :epoch])
    line.set_3d_properties(data[2, :epoch])
 
from matplotlib.animation import FuncAnimation
 
ani = FuncAnimation(fig, animate, EPOCHS, fargs=(data, line), interval=20000/EPOCHS)
 
plt.show()

