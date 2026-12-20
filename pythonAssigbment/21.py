# 21.py - Two clubs
cricket = {"Ali", "Sara", "Hamza", "Usman"}
hockey = {"Usman", "Bilal", "Sara"}
print(len(cricket | hockey))
print(len(cricket & hockey))
print(len(cricket - hockey))
print(len(hockey - cricket))
print(len(cricket ^ hockey))