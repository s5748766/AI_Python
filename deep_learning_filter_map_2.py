import tensorflow as tf
import numpy as np

mnist=tf.keras.datasets.cifar10

_,(x_test,y_test)=mnist.load_data()

model=tf.keras.models.load_model('my_model.h5')

y_pred=model.predict(x_test[1:2])
print(y_pred, np.argmax(y_pred), np.argmax(y_test[1:2]))
import matplotlib.pyplot as plt

image=x_test[3]
filt=model.layers[0].get_weights()[0][...,-1]
filts=model.layers[0].get_weights()[0]
print(filts.shape) # 1.
image_pad=np.pad(image,((1,1),(1,1),(0,0)))

H,W,C=image.shape

convolution=np.zeros((H,W,24)) # 2.
print(convolution.shape)

for fn in range(24): # 3.
    for row in range(H):
        for col in range(W):
            window=image_pad[row:row+3,col:col+3]
            convolution[row,col,fn]=np.sum(window*filts[...,fn]) #4.
images=[]
for idx in range(24):
    images.append(convolution[...,idx])

plt.figure(figsize=(15,10)) # 4x6
for i in range(24):
    plt.subplot(4,6,i+1)
    plt.xticks([])
    plt.yticks([])
    plt.imshow(images[i],cmap=plt.cm.gray)
plt.show()
