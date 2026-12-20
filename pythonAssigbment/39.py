# 39.py - Vowels in a name
name = "abdullah"
vowels = set(name) & set("aeiou")
print(sorted(vowels))
print(len(vowels))