# Day 4 - Exercise 4: Multiplication Table and Even Numbers
# Practices range(start, stop) and range(start, stop, step).

n = int(input("Enter a number for its multiplication table: "))

# Part A: Table from n x 1 to n x 10 (stop at 11 so 10 is included)
print(f"\nMultiplication table of {n}:")
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

# Part B: Even numbers from 2 to 20 using step = 2
print("\nEven numbers from 2 to 20:")
for even in range(2, 21, 2):
    print(even, end=" ")
print()
