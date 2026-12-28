# Day 3 - Program 2: User Input and Output
# input() always returns a string (str), so convert numbers with int() or float().

name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = float(input("Enter your marks (out of 100): "))

# Calculate age next year
next_year_age = age + 1

# Print a clean summary using f-strings
print(f"\nHello, {name}!")
print(f"This year you are {age}. Next year you will be {next_year_age}.")
print(f"Your marks: {marks} / 100")
