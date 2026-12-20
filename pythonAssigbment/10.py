# 10. Copy or same list?
a = ["x", "y"]
b = a
c = a.copy()
a.append("z")
print(a)
print(b)
print(c)