# Day 4 - Exercise 5: Sum Until Zero
# Uses a while loop that stops when the user enters 0.

total = 0
count = 0

num = int(input("Enter an integer (0 to stop): "))

while num != 0:
    total = total + num
    count = count + 1
    num = int(input("Enter an integer (0 to stop): "))

print(f"\nNon-zero numbers entered: {count}")
print(f"Total sum: {total}")
