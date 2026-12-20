# 25.py - Change the original set
x = {1, 2, 3, 4}
y = {3, 4, 5}
u = x.union(y)
print(len(u))
print(len(x))
x.intersection_update(y)
print(sorted(x))