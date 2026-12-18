# # # # Problem: Write a function to calculate and return the square of a number.

# # # def square(num):
# # #     print(num * num)
    
# # # x = square(5)
# # # print(x)


# # # 2. Function with Multiple Parameters

# # def add(a,b):
# #     return a+b

# # print(add(5,8))

# def multiply(a,b):
#     return a * b

# print(multiply(5,8))
# print(multiply("Hi ",3))


# 4. Function Returning Multiple Values

# Problem: Create a function that returns both the area and circumference of a circle given its radius.


# import math

# def circle_properties(radius):
#     if radius < 0:
#         raise ValueError("Radius negative nahi ho sakta")
#     area = math.pi * radius ** 2
#     circumference = 2 * math.pi * radius
#     return area, circumference


# # Test
# area, circumference = circle_properties(5)
# print(f"Area: {area:.2f}")                  # 78.54
# print(f"Circumference: {circumference:.2f}")  # 31.42



# 5. Default Parameter Value
# Problem: Write a function that greets a user. If no name is provided, it should greet with a default name.

# def greet(name="Guest"):
#     return f"Hello, {name}! Welcome."


# # Test
# print(greet("Ali"))   # Hello, Ali! Welcome.
# print(greet())        # Hello, Guest! Welcome.




# 6. Lambda Function
# Problem: Create a lambda function to compute the cube of a number.


# cube = lambda x: x ** 3


# # Test
# print(cube(3))    # 27
# print(cube(5))    # 125
# print(cube(-2))   # -8



# 7. Function with *args
# Problem: Write a function that takes variable number of arguments and returns their sum.


# def add_all(*args):
#     total = 0
#     for num in args:
#         total += num
#     return total


# # Test
# print(add_all(1, 2, 3))          # 6
# print(add_all(10, 20, 30, 40))   # 100
# print(add_all(5))                # 5
# print(add_all())                 # 0




# 8. Function with **kwargs
# Problem: Create a function that accepts any number of keyword arguments and prints them in the format key: value.


# def print_info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")


# # Test
# print_info(name="Ali", age=20, city="Lahore")
# print("---")
# print_info(language="Python", level="Beginner")


# 9. Generator Function with yield
# Problem: Write a generator function that yields even numbers up to a specified limit.


# def even_numbers(limit):
#     for num in range(0, limit + 1, 2):
#         yield num


# # Test
# for n in even_numbers(10):
#     print(n)



10. Recursive Function
Problem: Create a recursive function to calculate the factorial of a number.



def factorial(n):
    if n < 0:
        raise ValueError("Factorial negative number ka nahi hota")
    if n == 0 or n == 1:      # base case
        return 1
    return n * factorial(n - 1)   # recursive case


# Test
print(factorial(0))   # 1
print(factorial(1))   # 1
print(factorial(5))   # 120
print(factorial(7))   # 5040
