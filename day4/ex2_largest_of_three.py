# Day 4 - Exercise 2: Largest of Three Numbers
# Compares three numbers and handles ties cleanly.

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if a == b and b == c:
    print(f"All three numbers are equal: {a}")
elif a >= b and a >= c:
    print(f"Largest number is: {a}")
elif b >= a and b >= c:
    print(f"Largest number is: {b}")
else:
    print(f"Largest number is: {c}")
