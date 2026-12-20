# 16.py - Update a fixed tuple
prices = (250, 400, 150)
temp = list(prices)
temp[1] = 450
prices = tuple(temp)
print(prices)

prices += (600,)
print(prices)