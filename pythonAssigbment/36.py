# 36.py - Result card
result = {"name": "Hamza", "subjects": ["Eng", "Maths", "CS"], "marks": (80, 90, 85)}
print(result["name"].upper())
print(len(result["subjects"]))
print(result["subjects"][1])
total = sum(result["marks"])
print(total)
print(round(total / len(result["marks"]), 2))