import tensorflow as tf
import numpy as np

X =np.random.randint(0,256,(5000,227,227,3))
YT=np.random.randint(0,1000,(5000,))
x =np.random.randint(0,256,(1000,227,227,3))
yt=np.random.randint(0,1000,(1000,))

model=tf.keras.Sequential([
    tf.keras.layers.Input(shape=(227,227,3)),
    tf.keras.layers.Conv2D(96,(11,11),(4,4)),
    tf.keras.layers.MaxPooling2D((3,3),(2,2)),
    tf.keras.layers.Conv2D(256,(5,5),(1,1),padding='same', activation='relu'),
    tf.keras.layers.MaxPooling2D((3,3),(2,2)),
    tf.keras.layers.Conv2D(384,(3,3),(1,1),padding='same', activation='relu'),
    tf.keras.layers.Conv2D(384,(3,3),(1,1),padding='same', activation='relu'),
    tf.keras.layers.Conv2D(256,(3,3),(1,1),padding='same', activation='relu'),
    tf.keras.layers.MaxPooling2D((3,3),(2,2)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(4096,activation='relu'),
    tf.keras.layers.Dense(4096,activation='relu'),
    tf.keras.layers.Dense(1000,activation='softmax')
])

model.compile(optimizer='adam',
                loss='sparse_categorical_crossentropy',
                metrics=['accuracy'])

model.fit(X,YT,epochs=5)

model.evaluate(x,yt)
