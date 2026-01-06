import tensorflow as tf
import numpy as np
mnist=tf.keras.datasets.cifar10
_,(x_test,y_test)=mnist.load_data()
model=tf.keras.models.load_model('my_model.h5')
y_pred=model.predict(x_test[1:2])
print(y_pred, np.argmax(y_pred), np.argmax(y_test[1:2]))
import matplotlib.pyplot as plt
image=x_test[2]
filt=model.layers[0].get_weights()[0][...,-1]
filts=model.layers[0].get_weights()[0]
image_pad=np.pad(image,((1,1),(1,1),(0,0)))
H,W,C=image.shape
convolution=np.zeros((H,W,1))
for row in range(H):
    for col in range(W):
        window=image_pad[row:row+3,col:col+3]
        convolution[row,col]=np.sum(window*filt)
plt.imshow(convolution,cmap=plt.cm.gray)
plt.show()