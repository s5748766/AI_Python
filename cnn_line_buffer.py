# ===============================
# 1. 파라미터
# ===============================
IN_H = 28
IN_W = 28
WIN = 5
OUT_H = IN_H - WIN + 1 # 24
OUT_W = IN_W - WIN + 1 # 24

# ===============================
# 2. 입력 데이터 생성 (0~139 반복)
# ===============================
input_img = []
val = 0
for y in range(IN_H):
    row = []
    for x in range(IN_W):
        row.append(val)
        val = (val + 1) % 140 # 0~139 반복
    input_img.append(row)
    
# ===============================
# 3. 슬라이딩 윈도우 생성
# ===============================
windows = [] # windows[win_y][win_x][5][5]

for wy in range(OUT_H):
    row_windows = []
    for wx in range(OUT_W):
        window = []
        for ky in range(WIN):
            window_row = []
            for kx in range(WIN):
                window_row.append(input_img[wy + ky][wx + kx])
            window.append(window_row)
        row_windows.append(window)
    windows.append(row_windows)

# ===============================
# 4. Verilog 검증용 출력
# ===============================
# 입력 이미지 출력

print("\n// INPUT IMAGE 28x28")

for y in range(IN_H):
    line = ", ".join(f"{v:3d}" for v in input_img[y])
    print(f"// [{y:02d}] {line}")
# 윈도우 출력
for wy in range(OUT_H):
    for wx in range(OUT_W):
        print(f"\n// WINDOW @ (oy={wy}, ox={wx})")
        for ky in range(WIN):
            line = ", ".join(f"{v:3d}" for v in windows[wy][wx][ky])
            print(f"// {line}")
