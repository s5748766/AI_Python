import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# MNIST 데이터셋 로드
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

# 데이터 정규화 및 reshape: (batch, 784)
x_train = x_train.reshape(-1, 784).astype("float32") / 255
x_test = x_test.reshape(-1, 784).astype("float32") / 255

# 레이블 인코딩
y_train = keras.utils.to_categorical(y_train, 10)
y_test = keras.utils.to_categorical(y_test, 10)

# FCN 모델 정의
model = keras.Sequential()

# 입력 레이어
model.add(layers.Input(shape=(784,)))

# 은닉층 1
model.add(layers.Dense(units=512, activation="relu"))

# 은닉층 2
model.add(layers.Dense(units=256, activation="relu"))

# 출력층
model.add(layers.Dense(units=10, activation="softmax"))

# 모델 요약
model.summary()

# 컴파일
model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# 훈련
model.fit(
    x_train, y_train,
    epochs=20,
    batch_size=128,
    validation_data=(x_test, y_test)
)

# 저장
model.save("C:/Users/50/Desktop/AILabs/MNIST/data/mnist_fcn_model.keras")
