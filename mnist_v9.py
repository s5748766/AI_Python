import tensorflow as tf
import numpy as np

np.set_printoptions(suppress=True)

mnist = tf.keras.datasets.mnist

_, (x, yt) = mnist.load_data() #60000개의 학습데이터, 10000개의 검증데이터

x = x/255 # 10000x28x28
x = x.reshape((10000,784))

model = tf.keras.models.load_model('model.h5')

y=model.predict(x)
print(y[0])

print(np.argmax(y[0]), yt[0])

import matplotlib.pyplot as plt

x=x.reshape(10000,28,28)

plt.imshow(x[0])
plt.show()