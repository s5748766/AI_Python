import tensorflow as tf

mnist = tf.keras.datasets.mnist

(X, YT), (x, yt) = mnist.load_data() #60000개의 학습데이터, 10000개의 검증데이터

for row in range(28):
    for col in range(28):
        print('%4s' %X[0][row][col], end='')
    print()

