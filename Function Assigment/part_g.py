# G1. Calculator. calculator(a, b, op) handles + , - , * and / . Division by zero and
# unknown operators return a message instead of crashing.
# print(calculator(10, 5, "+"), calculator(10, 5, "/"), calculator(10, 0, "/"),
# calculator(10, 5, "%"))
# # Expected output: 15 2.0 Cannot divide by zero Unknown operation


# def calculator(a, b, op):
#     if op == "+":
#         return a + b
#     elif op == "-":
#         return a - b
#     elif op == "*":
#         return a * b
#     elif op == "/":
#         if b == 0:
#             return "Cannot divide by zero"
#         return a / b
#     else:
#         return "Unknown operation"

# print(calculator(10, 5, "+"), calculator(10, 5, "/"), calculator(10, 0, "/"),
#       calculator(10, 5, "%"))



# G2. Electricity bill. electricity_bill(units) uses these sample slab rates (not a real
# tariff): first 100 units Rs 10 each, next 100 units Rs 15 each, every unit above 200 Rs 20
# each.
# print(electricity_bill(80), electricity_bill(150), electricity_bill(250))
# # Expected output: 800 1750 3500
# 8 / 10


# def calculator(a, b, op):
#     if op == "+":
#         return a + b
#     elif op == "-":
#         return a - b
#     elif op == "*":
#         return a * b
#     elif op == "/":
#         if b == 0:
#             return "Cannot divide by zero"
#         return a / b
#     else:
#         return "Unknown operation"

# print(calculator(10, 5, "+"), calculator(10, 5, "/"), calculator(10, 0, "/"),
#       calculator(10, 5, "%"))



# G3. Password checker. check_password(p) returns the first problem it finds: shorter
# than 8 characters, no digit, or no capital letter. Otherwise Strong .
# print(check_password("abc"))
# print(check_password("abcdefgh"))
# print(check_password("abcdefg1"))
# print(check_password("Rohi2026x"))
# # Expected output:
# # Weak: too short
# # Weak: add a number
# # Weak: add a capital letter
# # Strong


# def check_password(p):
#     if len(p) < 8:
#         return "Weak: too short"

#     has_digit = False
#     has_capital = False
#     for ch in p:
#         if ch.isdigit():
#             has_digit = True
#         if ch.isupper():
#             has_capital = True

#     if not has_digit:
#         return "Weak: add a number"
#     if not has_capital:
#         return "Weak: add a capital letter"
#     return "Strong"

# print(check_password("abc"))
# print(check_password("abcdefgh"))
# print(check_password("abcdefg1"))
# print(check_password("Rohi2026x"))



# G4. Word counter. word_count(sentence) returns a dictionary of how many times each
# word appears, ignoring capital letters.
# print(word_count("the cat and the dog and the bird"))
# # Expected output: {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}


# def word_count(sentence):
#     counts = {}
#     for word in sentence.lower().split():
#         if word in counts:
#             counts[word] += 1
#         else:
#             counts[word] = 1
#     return counts

# print(word_count("the cat and the dog and the bird"))



# G5. Report card. report_card(name, *marks) returns total, average (one decimal place)
# and grade. Reuse your grade() from B6.
# print(report_card("Ayesha", 78, 85, 92))
# # Expected output: Ayesha: total 255, average 85.0, grade A


# def grade(avg):
#     if avg >= 80:
#         return "A"
#     elif avg >= 70:
#         return "B"
#     elif avg >= 60:
#         return "C"
#     elif avg >= 50:
#         return "D"
#     else:
#         return "F"

# def report_card(name, *marks):
#     total = sum(marks)
#     avg = total / len(marks)
#     return f"{name}: total {total}, average {avg:.1f}, grade {grade(avg)}"

# print(report_card("Ayesha", 78, 85, 92))



# G6. ATM. atm(balance, amount) returns a message and the new balance. Reject zero or
# negative amounts, amounts above the balance, and amounts that are not a multiple of
# 500.
# print(atm(10000, 3500))
# print(atm(10000, 2300))
# print(atm(2000, 5000))
# # Expected output:
# # ('Please collect your cash', 6500)
# # ('Enter a multiple of 500', 10000)
# # ('Insufficient balance', 2000)


# def atm(balance, amount):
#     if amount <= 0:
#         return "Invalid amount", balance
#     if amount > balance:
#         return "Insufficient balance", balance
#     if amount % 500 != 0:
#         return "Enter a multiple of 500", balance
#     return "Please collect your cash", balance - amount

# print(atm(10000, 3500))
# print(atm(10000, 2300))
# print(atm(2000, 5000))



# G7. Prime numbers. Write is_prime(n) , then primes_between(a, b) that uses
# is_prime to list every prime from a to b.
# 9 / 10
# print(is_prime(29), is_prime(21))
# print(primes_between(10, 30))
# # Expected output:
# # True False
# # [11, 13, 17, 19, 23, 29]


# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# def primes_between(a, b):
#     result = []
#     for n in range(a, b + 1):
#         if is_prime(n):
#             result.append(n)
#     return result

# print(is_prime(29), is_prime(21))
# print(primes_between(10, 30))



