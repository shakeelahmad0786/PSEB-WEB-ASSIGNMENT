# E1. A variable count = 0 is outside the function. Write increase() that adds 1 to it using
# global . Call it three times.
# increase()
# increase()
# increase()
# print(count)
# # Expected output: 3

# count = 0

# def increase():
#     global count
#     count += 1

# increase()
# increase()
# increase()
# print(count)


# E2. Predict the output before you run it, then explain it in one line.
# x = 10
# def show():
#  x = 5
#  print("inside:", x)
# show()
# print("outside:", x)
# # Expected output:
# # inside: 5
# # outside: 10

# x = 10
# def show():
#     x = 5
#     print("inside:", x)
# show()
# print("outside:", x)


# E3. Write a lambda square and use it.
# print(square(9))
# # Expected output: 81

# square = lambda n: n * n
# print(square(9))


# E4. Write a lambda add that takes two numbers.
# print(add(15, 25))
# # Expected output: 40

# add = lambda a, b: a + b
# print(add(15, 25))


# E5. Use map() with a lambda to double every number in nums = [1, 2, 3, 4, 5, 6] .
# # Expected output: [2, 4, 6, 8, 10, 12]

# nums = [1, 2, 3, 4, 5, 6]
# doubled = list(map(lambda n: n * 2, nums))
# print(doubled)


# E6. Use filter() with a lambda to keep only the even numbers of the same list.
# # Expected output: [2, 4, 6]
# 6 / 10

# nums = [1, 2, 3, 4, 5, 6]
# evens = list(filter(lambda n: n % 2 == 0, nums))
# print(evens)


# E7. Use map() to capitalise every name in ["ali", "sara", "hamza"] .
# # Expected output: ['Ali', 'Sara', 'Hamza']

# names = ["ali", "sara", "hamza"]
# capitalised = list(map(str.capitalize, names))
# print(capitalised)


# E8. Sort students = [("Ali", 72), ("Sara", 91), ("Hamza", 65)] by marks, highest
# first, using sorted() with a lambda as key .
# # Expected output: [('Sara', 91), ('Ali', 72), ('Hamza', 65)]

# students = [("Ali", 72), ("Sara", 91), ("Hamza", 65)]
# result = sorted(students, key=lambda s: s[1], reverse=True)
# print(result)


# E9. From prices = [1200, 450, 3000, 800] , keep only prices above 1000 using
# filter() .
# # Expected output: [1200, 3000]

# prices = [1200, 450, 3000, 800]
# expensive = list(filter(lambda p: p > 1000, prices))
# print(expensive)


# E10. Write apply_twice(func, value) that calls func on the value two times. A function
# can be passed like any other value.
# print(apply_twice(lambda n: n + 3, 10))
# # Expected output: 16

# def apply_twice(func, value):
#     return func(func(value))

# print(apply_twice(lambda n: n + 3, 10))

