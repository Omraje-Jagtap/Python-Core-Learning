# Question: Write a Python program to find the missing number in a list.

numbers = [1, 2, 3, 5, 6, 7]

n = 7

total = n * (n + 1) // 2
missing = total - sum(numbers)

print("Missing number:", missing)
