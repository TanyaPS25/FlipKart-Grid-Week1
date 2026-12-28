# Day 4: Five Conditional and Loop Exercises

Practice these five exercises on your own first (especially `range()`, which was marked as a weak area on Day 1).
Save your solutions in this `day4/` folder (or paste your code in chat) and I will check and run each one with you.

---

### Exercise 1: Grade Checker (`if` / `elif` / `else`)
Write a program `ex1_grade_checker.py` that asks the user for marks (0 to 100) and prints:
- `A` for 90 to 100
- `B` for 75 to 89
- `C` for 60 to 74
- `D` for 40 to 59
- `Fail` for 0 to 39
- `Invalid marks` if the number is below 0 or above 100

---

### Exercise 2: Largest of Three Numbers (`if` / `elif` / `else`)
Write a program `ex2_largest_of_three.py` that asks the user for three numbers and prints which one is the largest (handle ties cleanly too).

---

### Exercise 3: Sum from 1 to N (`for` loop + `range()`)
Write a program `ex3_sum_to_n.py` that asks for a positive integer `n`.
- Use a `for` loop with `range()` to add all numbers from `1` up to `n` **including `n`**.
- Print the final sum.
- *Tip to remember:* Think carefully about where `range(start, stop)` stops!

---

### Exercise 4: Multiplication Table and Even Numbers (`for` loop + `range()` with step)
Write a program `ex4_table_and_evens.py` that:
1. Asks the user for a number `n` and prints its multiplication table from `n x 1` to `n x 10` using `for` and `range()`.
2. Prints all even numbers from `2` to `20` (inclusive) using `range(start, stop, step)`.

---

### Exercise 5: Sum Until Zero (`while` loop)
Write a program `ex5_sum_until_zero.py` that uses a `while` loop to keep asking the user to enter integers.
- Stop when the user enters `0`.
- Print the total sum of all numbers entered, and how many non-zero numbers were entered.
