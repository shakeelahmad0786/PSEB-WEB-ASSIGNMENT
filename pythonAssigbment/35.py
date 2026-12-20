# 35.py - Nested dictionary
school = {
    "class9": {"teacher": "Ms. Hina", "students": 32},
    "class10": {"teacher": "Mr. Asad", "students": 28},
}
print(school["class10"]["teacher"])
school["class9"]["students"] += 2
print(school["class9"])
total = school["class9"]["students"] + school["class10"]["students"]
print(total)