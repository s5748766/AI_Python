def AND(x1, x2):
    w1, w2 = 0.4, 0.4 # 가지돌기의 두께
    b = -0.6 # 축삭돌기의 두께, 역치
    s = x1 * w1 + x2 * w2 + b 
    return 0 if s<=0 else 1 # (s<=0) > 1 : 0

def NAND(x1, x2):
    w1, w2 = 0.5, 0.5 # 가지돌기의 두께
    b = 1 # 축삭돌기의 두께, 역치
    s = x1 * w1 + x2 * w2 + b 
    return 0 if s<=0 else 1 # (s<=0) > 1 : 0

def OR(x1, x2):
    w1, w2 = 0.6, 0.6 # 가지돌기의 두께
    b = 0.5 # 축삭돌기의 두께, 역치
    s = x1 * w1 + x2 * w2 + b 
    return 0 if s<=0 else 1 # (s<=0) > 1 : 0

def XOR(x1, x2):
    h1 = OR(x1, x2)
    h2 = NAND(x1, x2)
    return AND(h1, h2)

print(AND(0, 1))
print(NAND(1, 2))
print(OR(2, 1))
print(XOR(2, 2))
