import tensorflow as tf

model=tf.keras.Sequential([
    tf.keras.layers.Input(shape=(66,200,3)),
    tf.keras.layers.Conv2D(24,(5,5),(2,2)),
    tf.keras.layers.Conv2D(36,(5,5),(2,2)),
    tf.keras.layers.Conv2D(48,(5,5),(2,2)),
    tf.keras.layers.Conv2D(64,(3,3),(1,1)),
    tf.keras.layers.Conv2D(64,(3,3),(1,1)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(100),
    tf.keras.layers.Dense(50),
    tf.keras.layers.Dense(10),
    tf.keras.layers.Dense(1)
])

model.summary()