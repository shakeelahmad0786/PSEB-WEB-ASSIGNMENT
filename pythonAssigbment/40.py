# 40.py - Phone book
book = {"Ali": "0300-1111111", "Sara": "0321-2222222"}
book["Bilal"] = "0333-3333333"
book["Ali"] = "0300-9999999"
print(book.get("Zara", "Not found"))
print(sorted(book))
print(len(book))