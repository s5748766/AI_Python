x = 3.14
w = 2.72
a = 1.1
b = 1.1
y = x * w
m = a * b

print("x = ", x)
print("w = ", w)
print("y = ", y)
print("m = ", m)

# x(floating point : 32bits) -> xp(fixed-point : 32bits)
# w(floating point : 32bits) -> wp(fixed-point : 32bits)
xp = x * 2**16
wp = w * 2**16
ap = a * 2**16
bp = b * 2**16
print("xp = ", xp)
print("wp = ", wp)
print("ap = ", ap)
print("bp = ", bp)


xpr = round(x * 2**16)
wpr = round(w * 2**16)
apr = round(a * 2**16)
bpr = round(b * 2**16)
yp = xpr * wpr
mp = apr * bpr

print("xpr = ", xpr)
print("wpr = ", wpr)
print("yp = ", yp)
print("apr = ", apr)
print("bpr = ", bpr)
print("mp = ", mp)


print("yp/2**16/2**16 = ", yp/2**16/2**16)
print("yp>>16 = ", yp>>16)
print("yp>>16>>16 = ", yp>>16>>16)
print("(yp>>16)/2**16 = ", (yp>>16)/2**16)
print("mp>>16 = ", mp>>16)

