import numpy as np
 
x=2
yT=10
 
w = np.random.uniform(-2, 2, 4)
b = np.random.uniform(-2, 2, 4)
print('w:',w)
print('b:',b)
y=x*w+b
E=(y-yT)**2/2
print('x*w:',x*w)
print('y:', y)
print('E:', E)