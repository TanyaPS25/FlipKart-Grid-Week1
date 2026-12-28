# Day 4 - Exercise 3: Sum from 1 to N
# Practices for loop and range().
# Remember: range(start, stop) stops BEFORE 'stop'.
# So to include n, we use range(1, n + 1).

n = int(input("Enter a positive integer n: "))

if n < 1:
    print("Please enter a positive integer (1 or greater).")
else:
    total = 0
    for i in range(1, n + 1):
        total = total + i
    print(f"Sum from 1 to {n} is: {total}")
