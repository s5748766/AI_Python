from math import exp as e
v1 = 1.3
v2 = 5.1
v3 = 2.2
v4 = 0.7
v5 = 1.1
max_val = 5.1
em1 = v1 - max_val
em2 = v2 - max_val
em3 = v3 - max_val
em4 = v4 - max_val
em5 = v5 - max_val

print(e(v1),e(v2),e(v3),e(v4),e(v5))
sumY = e(v1)+e(v2)+e(v3)+e(v4)+e(v5)
print(sumY)
print(e(v1)/sumY,e(v2)/sumY,e(v3)/sumY,e(v4)/sumY,e(v5)/sumY)

print(e(em1),e(em2),e(em3),e(em4),e(em5))
sumYc = e(em1)+e(em2)+e(em3)+e(em4)+e(em5)
print(sumYc)
print(e(em1)/sumYc,e(em2)/sumYc,e(em3)/sumYc,e(em4)/sumYc,e(em5)/sumYc)

E=-(