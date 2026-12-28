# Day 1: Baseline Assessment (Programming and Logic)

- **Project:** FlipKart-Grid-Week1
- **Date:** 2026-12-28
- **Score:** 8.5 / 10 (85%)
- **Scoring Rule:** Honest baseline score (1 mark per question). Student answers below are kept exactly as submitted, without corrections.

## Questions, My Answers, and Scores

### Q1. Data Types (0.5 / 1)
**Question:** What is the difference between `int`, `float`, `str`, and `bool`? Give one short example of each.

**My Answer:**
> int - 10, float - 10.5, str - "Hello", bool - True or False

**Feedback:** All four examples are right, but the written differences between the types were not explained.

---

### Q2. Operators (1 / 1)
**Question:** In Python, what do `10 // 3`, `10 % 3`, and `2 ** 3` evaluate to?

**My Answer:**
> 10 // 3 = 3, 10 % 3 = 1, 2 ** 3 = 8

**Feedback:** All three answers are right.

---

### Q3. Boolean Logic (1 / 1)
**Question:** If `a = True` and `b = False`, what does `(a and b) or (not b)` evaluate to?

**My Answer:**
> True

**Feedback:** Right.

---

### Q4. Conditionals (1 / 1)
**Question:** What does this code print?
```python
x = 12
if x > 15:
    print("High")
elif x > 10:
    print("Medium")
else:
    print("Low")
```

**My Answer:**
> Medium

**Feedback:** Right.

---

### Q5. Assignment vs. Equality (1 / 1)
**Question:** What is the difference between `=` and `==`?

**My Answer:**
> = assigns a value, == compares two values

**Feedback:** Right.

---

### Q6. Loops (0 / 1) — Weak Area
**Question:** What does this code print?
```python
total = 0
for i in range(1, 5):
    total = total + i
print(total)
```

**My Answer:**
> 5

**Feedback:** Incorrect. Marked as a **weak area: loops and `range()`**.

---

### Q7. While Loops (1 / 1)
**Question:** What causes an infinite `while` loop, and how do you prevent it?

**My Answer:**
> A while loop runs forever if its condition never becomes False. Use i += 1 to update the variable.

**Feedback:** Clear explanation of the cause and a valid way to avoid it.

---

### Q8. Logic Pattern (1 / 1)
**Question:** What is the next number in the sequence `2, 6, 12, 20, 30, ?` and what is the pattern?

**My Answer:**
> 42 (differences: +4, +6, +8, +10, +12)

**Feedback:** Right number and clear pattern.

---

### Q9. Edge Case / Error Handling (1 / 1)
**Question:** If a program computes `a / b`, what input causes an error, and how would you prevent it?

**My Answer:**
> Dividing by 0 causes ZeroDivisionError. Avoid it using if b != 0.

**Feedback:** Right error name and safe check.

---

### Q10. Problem Solving (1 / 1)
**Question:** In plain steps (or simple Python), how would you check whether a given integer `n` is even or odd?

**My Answer:**
> If n % 2 == 0 it is even, otherwise odd.

**Feedback:** Right logic.

---

## Score Summary

| Question | Topic | Score | Status |
|---|---|---|---|
| Q1 | Data types | 0.5 / 1 | Partial (examples right, definitions missing) |
| Q2 | Operators | 1 / 1 | Correct |
| Q3 | Boolean logic | 1 / 1 | Correct |
| Q4 | Conditionals | 1 / 1 | Correct |
| Q5 | Assignment vs. equality | 1 / 1 | Correct |
| Q6 | Loops and `range()` | 0 / 1 | Weak area |
| Q7 | While loops | 1 / 1 | Correct |
| Q8 | Logic pattern | 1 / 1 | Correct |
| Q9 | Edge case / error handling | 1 / 1 | Correct |
| Q10 | Problem solving | 1 / 1 | Correct |
| **Total** | | **8.5 / 10 (85%)** | |

## Weak Areas Identified
- **Loops and `range()` (Q6):** Needs practice tracing `for` loops and understanding which numbers `range()` produces.
- **Explaining data types in words (Q1 — minor gap):** Examples were accurate; just need to remember short definitions of each type.
