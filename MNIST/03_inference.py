import numpy as np
from PIL import Image

# --------- Utility functions ---------

def load_image_uint8(path):
    img = Image.open(path).convert('L')
    img = img.resize((28, 28))
    return np.array(img, dtype=np.uint8).flatten()  # shape: (784,)


def load_weights_hex(path, shape):
    with open(path, 'r') as f:
        hex_vals = []
        for line in f:
            tokens = line.strip().split()
            hex_vals.extend([int(tok, 16) for tok in tokens])

    int8_vals = np.array(hex_vals, dtype=np.uint8).astype(np.int16)
    int8_vals[int8_vals > 127] -= 256
    return int8_vals.reshape(shape)

def fully_connected_uint8_int8(input_uint8, weight_int8):
    return np.dot(input_uint8.astype(np.int32), weight_int8.astype(np.int32))

def relu(x):
    return np.maximum(0, x)

def softmax(x):
    e_x = np.exp(x - np.max(x))
    return e_x / np.sum(e_x)

def log_vector(f, title, vec, fmt="{:03d}: {}\n"):
    f.write(f"\n==== {title} ====\n")
    for i, val in enumerate(vec):
        f.write(fmt.format(i, val))

# --------- Main inference function ---------

def run_int8_fcn_inference(img_path, w1_path, w2_path, w3_path, log_path="int8_fcn_inference_log.txt"):
    # Load input & weights
    input_vec = load_image_uint8(img_path)  # shape: (784,)
    W1 = load_weights_hex(w1_path, (784, 60))  # input 784
    W2 = load_weights_hex(w2_path, (60, 30))  #
    W3 = load_weights_hex(w3_path, (30, 10))  #

    # Layer 1
    out1 = fully_connected_uint8_int8(input_vec, W1)       # (60,) int32
    out1_relu = relu(out1)

    # Layer 2
    out2 = fully_connected_uint8_int8(out1_relu, W2)       # (30,) int32
    out2_relu = relu(out2)

    # Layer 3
    out3 = fully_connected_uint8_int8(out2_relu, W3)       # (10,) int32

    # Softmax (for final class prob)
    probs = softmax(out3.astype(np.float32))
    pred_class = np.argmax(probs)

    # Logging
    with open(log_path, 'w') as f:
        log_vector(f, "Input Vector (uint8, 784)", input_vec)
        log_vector(f, "Layer 1 Output (int32)", out1)
        log_detailed_node_computation(f, "Layer 1", input_vec, W1, out1)
        log_vector(f, "Layer 1 ReLU (int32)", out1_relu)
        log_vector(f, "Layer 2 Output (int32)", out2)
        log_detailed_node_computation(f, "Layer 2", out1_relu, W2, out2)
        log_vector(f, "Layer 2 ReLU (int32)", out2_relu)
        log_vector(f, "OUTPUT Layer Output (int32)", out3)
        log_detailed_node_computation(f, "OUTPUT Layer", out2_relu, W3, out3)
        log_vector(f, "Softmax Probabilities (float32)", probs, fmt="{:03d}: {:.6f}\n")

        f.write(f"\nPredicted Class: {pred_class}\n")

    print(f"[✓] Inference complete. Predicted class: {pred_class}")
    print(f"[✓] Logs saved to {log_path}")

def log_detailed_node_computation(f, layer_name, input_vec, weights, output_vec):
    f.write(f"\n==== {layer_name} Detailed Computation ====\n")
    for j in range(weights.shape[1]):  # output 노드 index
        f.write(f"\n-- Node {j:02d} --\n")
        acc = 0
        for i in range(len(input_vec)):
            w = weights[i][j]
            x = input_vec[i]
            mul = x * w
            acc += mul
            f.write(f"[INPUT {i:03d}]  {x:4d} * {w:4d} = {mul:6d}\n")
        f.write(f"[SUM] = {acc}\n")
# --------- Run example ---------

if __name__ == "__main__":
    run_int8_fcn_inference(
        img_path=r"C:\Users\50\Desktop\AILabs\MNIST\MNIST-JPG-training\7\1157.jpg",
        w1_path=r".\NETWORK\layer_1_weights_hex.txt",
        w2_path=r".\NETWORK\layer_2_weights_hex.txt",
        w3_path=r".\NETWORK\layer_3_weights_hex.txt"
    )