# D1. add_all(*numbers) adds any number of values.
# print(add_all(5, 10), add_all(1, 2, 3, 4, 5))
# # Expected output: 15 15

# def add_all(*numbers):
#     total = 0
#     for n in numbers:
#         total += n
#     return total

# print(add_all(5, 10), add_all(1, 2, 3, 4, 5))


# D2. average(*marks) returns the average of any number of marks.
# print(average(80, 90, 70), average(55, 65))
# # Expected output: 80.0 60.0

# def average(*marks):
#     return sum(marks) / len(marks)

# print(average(80, 90, 70), average(55, 65))


# D3. longest_word(*words) returns the longest word.
# print(longest_word("tea", "programming", "code"))
# # Expected output: programming

# def longest_word(*words):
#     longest = words[0]
#     for w in words:
#         if len(w) > len(longest):
#             longest = w
#     return longest

# print(longest_word("tea", "programming", "code"))


# D4. print_details(**info) prints every key and value it receives.
# print_details(name="Ahmed", age=22, city="Karachi")
# # Expected output:
# # name: Ahmed
# # age: 22
# # city: Karachi

# def print_details(**info):
#     for key, value in info.items():
#         print(f"{key}: {value}")

# print_details(name="Ahmed", age=22, city="Karachi")


# D5. order_summary(customer, *items, **extras) uses all three kinds of parameter.
# order_summary("Fatima", "Burger", "Fries", delivery="Yes", payment="Cash")
# # Expected output:
# # Customer: Fatima
# # Items: Burger, Fries
# # delivery = Yes
# # payment = Cash

# def order_summary(customer, *items, **extras):
#     print(f"Customer: {customer}")
#     print("Items:", ", ".join(items))
#     for key, value in extras.items():
#         print(f"{key} = {value}")

# order_summary("Fatima", "Burger", "Fries", delivery="Yes", payment="Cash")
