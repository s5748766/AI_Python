# fc_in_from_pool2.py

LAYER_3_S_X_INV = 12719   # convnet_params.c 값
INT8_MIN = -127
INT8_MAX = 127

def sat_int8(x):
    return max(INT8_MIN, min(INT8_MAX, x))

# 1) pool2 출력(Q16) 로드
with open("pool2_out_q16.txt") as f:
    pool2_q16 = [int(line.strip()) for line in f]

assert len(pool2_q16) == 48, len(pool2_q16)

fc_in = []

for x_q16 in pool2_q16:
    # (x * s_x_inv) : Q16 * Q16 = Q32
    p = x_q16 * LAYER_3_S_X_INV

    # rounding (C 코드와 동일)
    p += (1 << 15)

    # >>16 → Q16
    y_q16 = p >> 16

    # Q16 → Q0 (round)
    y_q0 = (y_q16 + (1 << 15)) >> 16

    fc_in.append(sat_int8(y_q0))

# 2) fc_in.memh 생성
with open("fc_in.memh", "w") as f:
    for v in fc_in:
        f.write(f"{(v & 0xFF):02X}\n")

print("fc_in.memh 생성 완료")
