# 34.py - Copy a dictionary
course = {"title": "Python", "fee": 5000}
same = course
backup = course.copy()
same["fee"] = 6000
print(course["fee"])
print(same["fee"])
print(backup["fee"])