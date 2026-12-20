# B1. square(n) returns n × n. print(square(6), square(12)) # Expected output: 36 144

# def square(n):
#     return n*n

# print(square(6) , square(12))

# B2. area_rectangle(length, width) returns the area. print(area_rectangle(8, 5)) # Expected output: 40

# def area_rectangle(length , width):
#     return length * width

# print(area_rectangle(8,5))


# B3. is_even(n) returns True if n is even, else False . print(is_even(10), is_even(7)) # Expected output: True False

# def is_even(n):
#     return n % 2 ==0

# print(is_even(10) , is_even(7))
      
# B4. c_to_f(celsius) converts Celsius to Fahrenheit (F = C × 9 / 5 + 32).
# print(c_to_f(37), c_to_f(0))
# Expected output: 98.6 32.0

# def c_to_f(celsius):
#     return celsius * 9 / 5 + 32

# print(c_to_f(37))
# print(c_to_f(0))


# B5. max_of_three(a, b, c) returns the largest number. Don’t use the built-in max() .
# print(max_of_three(12, 45, 9))
# # Expected output: 45

# def max_of_three(a, b, c):
#     largest = a
#     if b > largest:
#         largest = b
#     if c > largest:
#         largest = c
#     return largest

# print(max_of_three(12, 45, 9))


# B7. count_vowels(text) returns how many vowels (a, e, i, o, u) the text has, capital or
# small.
# print(count_vowels("Bahawalpur"))
# # Expected output: 4


# def count_vowels(text):
#     count = 0
#     for ch in text.lower():
#         if ch in "aeiou":
#             count += 1
#     return count

# print(count_vowels("Bahawalpur"))


# B8. min_max(numbers) returns two values: the smallest and the largest number in a list.
# Then unpack them into two variables.
# print(min_max([45, 12, 78, 3, 56]))
# lowest, highest = min_max([45, 12, 78, 3, 56])
# print(lowest, highest)
# # Expected output:
# # (3, 78)
# # 3 78


# def min_max(numbers):
#     smallest = numbers[0]
#     largest = numbers[0]
#     for n in numbers:
#         if n < smallest:
#             smallest = n
#         if n > largest:
#             largest = n
#     return smallest, largest

# print(min_max([45, 12, 78, 3, 56]))
# lowest, highest = min_max([45, 12, 78, 3, 56])
# print(lowest, highest)


# B9. total_bill(prices) adds up a list of prices using a loop (don’t use sum() ).
# print(total_bill([250, 120, 80, 550]))
# # Expected output: 1000


# def total_bill(prices):
#     total = 0
#     for price in prices:
#         total += price
#     return total

# print(total_bill([250, 120, 80, 550]))

# B10. reverse_text(text) returns the text backwards.
# print(reverse_text("Python"))
# # Expected output: nohtyP


# def reverse_text(text):
#     return text[::-1]

# print(reverse_text("Python"))


# B11. is_palindrome(word) returns True if the word reads the same backwards, ignoring
# capital letters.print(is_palindrome("Madam"), is_palindrome("Lahore"))
# # Expected output: True False

# def is_palindrome(word):
#     word = word.lower()
#     return word == word[::-1]

# print(is_palindrome("Madam"), is_palindrome("Lahore"))

