# F1. countdown(n) prints n down to 1, then Go! . No loops.
# countdown(3)
# # Expected output:
# # 3
# # 2
# # 1
# # Go!

# def countdown(n):
#     if n == 0:
#         print("Go!")
#         return
#     print(n)
#     countdown(n - 1)

# countdown(3)


# F2. factorial(n) returns n! (5! = 5 × 4 × 3 × 2 × 1).
# print(factorial(5))
# # Expected output: 120

# def factorial(n):
#     if n <= 1:
#         return 1
#     return n * factorial(n - 1)

# print(factorial(5))


# F3. sum_to(n) returns 1 + 2 + … + n.
# 7 / 10
# print(sum_to(10))
# # Expected output: 55

# def sum_to(n):
#     if n <= 0:
#         return 0
#     return n + sum_to(n - 1)

# print(sum_to(10))


# F4. fib(n) returns the nth Fibonacci number (0, 1, 1, 2, 3, 5, …). Print the first ten.
# print([fib(i) for i in range(10)])
# # Expected output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

# def fib(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fib(n - 1) + fib(n - 2)

# print([fib(i) for i in range(10)])


# F5. power(base, exp) without ** or loops.
# print(power(3, 4))
# # Expected output: 81

# def power(base, exp):
#     if exp == 0:
#         return 1
#     return base * power(base, exp - 1)

# print(power(3, 4))


# F6. digit_sum(n) adds the digits of a number.
# print(digit_sum(4567))
# # Expected output: 22

# def digit_sum(n):
#     if n == 0:
#         return 0
#     return (n % 10) + digit_sum(n // 10)

# print(digit_sum(4567))

