import tensorflow as tf

mnist=tf.keras.datasets.cifar100

(X,YT),(x,yt)=mnist.load_data()

print(set(YT.reshape(50000,).tolist()))