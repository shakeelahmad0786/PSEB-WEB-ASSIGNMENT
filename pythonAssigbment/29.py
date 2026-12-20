# 29.py - Remove from a dictionary
laptop = {"brand": "HP", "ram": "16GB", "storage": "512GB", "color": "Silver"}
print(laptop.pop("storage"))
print(laptop.popitem())
del laptop["ram"]
print(laptop)