# 33.py - setdefault()
settings = {"theme": "dark"}
print(settings.setdefault("theme", "light"))
print(settings.setdefault("font", "Arial"))
print(settings)
# theme pehle se maujood tha, aur setdefault() sirf tab value set karta hai
# jab key na ho. Is liye "dark" hi raha, "light" nahi bana.