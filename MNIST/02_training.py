import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Flatten

# MNIST 데이터 로드 및 전처리
(x_train, y_train), (x_test, y_test) = mnist.load_data()
x_train_resized = tf.image.resize(x_train[..., np.newaxis], (28, 28)).numpy()
x_test_resized = tf.image.resize(x_test[..., np.newaxis], (28, 28)).numpy()
x_train_resized = np.round(x_train_resized).astype(np.uint8)
x_test_resized = np.round(x_test_resized).astype(np.uint8)

# 모델 정의 (바이어스 제거)
model = Sequential([
    Flatten(input_shape=(28, 28, 1)),
    Dense(60, activation='relu', use_bias=False),
    Dense(30, activation='relu', use_bias=False),
    Dense(10, activation='softmax', use_bias=False)
])
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.fit(x_train_resized, y_train, epochs=100, validation_split=0.1)

# 양자화 함수
def quantize_params(params):
    scale = np.max(np.abs(params)) / 127
    params_quantized = np.round(params / scale).astype(np.int8)
    return params_quantized, scale

# NETWORK 디렉토리 생성
os.makedirs("NETWORK", exist_ok=True)

# 저장 함수
def save_params(layer_idx, weights):
    weights_q, w_scale = quantize_params(weights)

    # Decimal 저장
    np.savetxt(f'NETWORK/layer_{layer_idx}_weights_dec.txt', weights_q, fmt='%d')

    # Hex 저장
    with open(f'NETWORK/layer_{layer_idx}_weights_hex.txt', 'w') as f:
        for row in weights_q:
            hex_row = [f'{np.uint8(val):02X}' for val in row]  # int8 → unsigned hex
            f.write(' '.join(hex_row) + '\n')

# 모든 레이어 저장
for idx, layer in enumerate(model.layers):
    if isinstance(layer, Dense):
        weights = layer.get_weights()[0]
        save_params(idx, weights)


print("Quantization and parameter extraction complete. Files saved in 'NETWORK' directory.")
