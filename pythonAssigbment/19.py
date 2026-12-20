# 19.py - Add to a set
fruits = {"mango", "apple"}
fruits.add("guava")
print(len(fruits))
fruits.add("mango")
print(len(fruits))
fruits.update(["peach", "apple", "plum"])
print(len(fruits))
print("plum" in fruits)