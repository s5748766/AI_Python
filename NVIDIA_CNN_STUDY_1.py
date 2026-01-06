import tensorflow as tf
import numpy as np

x_train=np.random.randint(0,256,(16000,66,200,3))
x_test=np.random.randint(0,256,(1000,66,200,3))

y_train=np.random.randint(0,10,(16000,))
y_test=np.random.randint(0,10,(1000,))

x_train=x_train.reshape((16000,66,200,3))
x_test=x_test.reshape((1000,66,200,3))

x_train,x_test=x_train/255,x_test/255 # Normalization

print(x_train.shape, x_test.shape)

model=tf.keras.Sequential([
    tf.keras.layers.Input(shape=(66,200,3)),
    tf.keras.layers.Conv2D(24,(5,5),(2,2),activation='relu'),
    tf.keras.layers.Conv2D(36,(5,5),(2,2),activation='relu'),
    tf.keras.layers.Conv2D(48,(5,5),(2,2),activation='relu'),
    tf.keras.layers.Conv2D(64,(3,3),(1,1),activation='relu'),
    tf.keras.layers.Conv2D(64,(3,3),(1,1),activation='relu'),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(100,activation='relu'),
    tf.keras.layers.Dense(50,activation='relu'),
    tf.keras.layers.Dense(10,activation='softmax')
])

model.summary()

model.compile(optimizer='adam',
                loss='sparse_categorical_crossentropy',
                metrics=['accuracy'])

model.fit(x_train,y_train,epochs=5)

model.evaluate(x_test,y_test)