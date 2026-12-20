# C1. greet(name, message="Good morning") : the message is optional.
# greet("Sana")
# greet("Usman", "Good evening")
# # Expected output:
# # Good morning, Sana!
# # Good evening, Usman!

# def greet(name, message="Good morning"):
#     print(f"{message}, {name}!")

# greet("Sana")
# greet("Usman", "Good evening")


# C2. power(base, exp=2) returns base to the power exp; squares by default.
# print(power(5), power(2, 10))
# # Expected output: 25 1024

# def power(base, exp=2):
#     return base ** exp

# print(power(5), power(2, 10))


# C3. make_profile(name, age, city="Bahawalpur") returns one line. Call it once with
# positional arguments and once with keyword arguments in a different order.
# print(make_profile("Ali", 21))
# print(make_profile(age=19, name="Hira", city="Multan"))
# # Expected output:
# # Ali, 21, Bahawalpur
# # Hira, 19, Multan

# def make_profile(name, age, city="Bahawalpur"):
#     return f"{name}, {age}, {city}"

# print(make_profile("Ali", 21))
# print(make_profile(age=19, name="Hira", city="Multan"))


# C4. price_after_discount(price, discount=10) returns the price after a percentage
# discount.
# print(price_after_discount(2000), price_after_discount(2000, 25))
# # Expected output: 1800.0 1500.0

# def price_after_discount(price, discount=10):
#     return price - (price * discount / 100)

# print(price_after_discount(2000), price_after_discount(2000, 25))


# C5. student_card(name, roll, course="AI Web Engineering") returns a card line. Call
# it with keyword arguments only.
# print(student_card(roll=101, name="Zainab"))
# # Expected output: 101 | Zainab | AI Web Engineering

# def student_card(name, roll, course="AI Web Engineering"):
#     return f"{roll} | {name} | {course}"

# print(student_card(roll=101, name="Zainab"))
