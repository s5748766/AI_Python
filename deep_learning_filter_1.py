import tensorflow as tf
mnist=tf.keras.datasets.cifar10
(x_train,y_train),(x_test,y_test)=mnist.load_data()
x_train,x_test=x_train/255,x_test/255
model=tf.keras.Sequential([
    tf.keras.layers.Input(shape=(32,32,3)),
    tf.keras.layers.Conv2D(24,(3,3),(1,1),activation='relu'),
    tf.keras.layers.Conv2D(36,(3,3),(1,1),activation='relu'),
    tf.keras.layers.Conv2D(48,(3,3),(1,1),activation='relu'),
    tf.keras.layers.Conv2D(64,(3,3),(1,1),activation='relu'),
    tf.keras.layers.Conv2D(64,(3,3),(1,1),activation='relu'),
    tf.keras.layers.MaxPooling2D((2,2)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(100,activation='relu'),
    tf.keras.layers.Dense(50,activation='relu'),
    tf.keras.layers.Dense(10,activation='softmax'),
])
model.summary()
model.compile(optimizer='adam',
                loss='sparse_categorical_crossentropy',
                metrics=['accuracy'])

model.fit(x_train,y_train,epochs=5,validation_data=(x_test,y_test)) # 중간 테스트

model.save('my_model.keras')