# 42.py - Tuple of cities to a set and a dict
visited = ("Lahore", "Multan", "Lahore", "Quetta", "Multan")
print(len(visited))
print(len(set(visited)))
print(visited.count("Lahore"))
print(dict.fromkeys(visited, True))