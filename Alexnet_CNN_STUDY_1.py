import tensorflow as tf

model=tf.keras.Sequential([
    tf.keras.layers.Input(shape=(227,227,3)),
    tf.keras.layers.Conv2D(96,(11,11),(4,4)),
    tf.keras.layers.MaxPooling2D((3,3),(2,2)),
    tf.keras.layers.Conv2D(256,(5,5),(1,1),padding='same'),
    tf.keras.layers.MaxPooling2D((3,3),(2,2)),
    tf.keras.layers.Conv2D(384,(3,3),(1,1),padding='same'),
    tf.keras.layers.Conv2D(384,(3,3),(1,1),padding='same'),
    tf.keras.layers.Conv2D(256,(3,3),(1,1),padding='same'),
    tf.keras.layers.MaxPooling2D((3,3),(2,2)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(4096,activation='relu'),
    tf.keras.layers.Dense(4096,activation='relu'),
    tf.keras.layers.Dense(1000,activation='softmax')
])

model.summary()