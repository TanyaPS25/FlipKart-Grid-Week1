# Day 3 - Program 3: Simple Calculator
# Takes two numbers and prints basic arithmetic results safely.

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print(f"\n{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} ** {b} = {a ** b}")

# Avoid ZeroDivisionError by checking b before dividing
if b != 0:
    print(f"{a} / {b} = {a / b}")
    print(f"{a} // {b} = {a // b}")
    print(f"{a} % {b} = {a % b}")
else:
    print("Cannot divide by 0.")
