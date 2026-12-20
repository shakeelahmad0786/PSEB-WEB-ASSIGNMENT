# 15.py - Unpack a record
record = ("BSCS-12", "Sara", 20, "Multan", "A")
roll, name, *rest = record
print(roll)
print(name)
print(rest)

first, *middle, last = (5, 10, 15, 20)
print(first)
print(middle)
print(last)