# Learning Report — FlipKart-Grid-Week1

- **Date:** 2026-12-28
- **Repository:** `https://github.com/TanyaPS25/FlipKart-Grid-Week1.git`
- **Assistance Disclosure:** Code (Days 3–4 solutions) and notes/documentation (Days 2–5) were **AI-assisted by Antigravity**. Day 1 baseline answers are the student's own submitted answers and were scored honestly without altering them.

## Tasks Completed

| Day | Task | Status | Files |
|---|---|---|---|
| Day 1 | Baseline assessment in programming and logic (10 questions) | Done (student's own answers) | [day1/baseline_assessment.md](day1/baseline_assessment.md) |
| Day 2 | Verify IDE (VS Code), Python, and Git setup | Done | [day2/setup_check.md](day2/setup_check.md), [proofs/day2_setup_check.txt](proofs/day2_setup_check.txt) |
| Day 3 | Practice variables, data types, and input/output | Done | [day3/variables_and_types.py](day3/variables_and_types.py), [day3/user_input_output.py](day3/user_input_output.py), [day3/simple_calculator.py](day3/simple_calculator.py), [proofs/day3_output.txt](proofs/day3_output.txt) |
| Day 4 | Five conditional and loop exercises (with `range()` practice) | Done (AI-assisted solutions — review and re-try independently) | [day4/exercises.md](day4/exercises.md), [day4/ex1_grade_checker.py](day4/ex1_grade_checker.py) – [day4/ex5_sum_until_zero.py](day4/ex5_sum_until_zero.py), [proofs/day4_output.txt](proofs/day4_output.txt) |
| Day 5 | Record baseline results, README, and learning report | Done | [README.md](README.md), [LEARNING_REPORT.md](LEARNING_REPORT.md) |

## Baseline Score (Day 1)

- **Score:** **8.5 / 10 (85%)**
- All question details and verbatim answers are in [day1/baseline_assessment.md](day1/baseline_assessment.md).

## Weak Areas

- **Primary weak area — Loops and `range()` (Q6):** Scored `0 / 1`. Needs hands-on practice tracing `for` loops and remembering that `range(start, stop)` stops *before* `stop`.
- **Minor gap — Describing data types in words (Q1):** Scored `0.5 / 1`. Examples were correct, but short definitions of `int`, `float`, `str`, and `bool` were not written out.

## What I Learned / Key Takeaways

- `int` stores whole numbers, `float` stores decimal numbers, `str` stores text, and `bool` stores `True`/`False`.
- `input()` always returns a `str`, so `int()` or `float()` conversion is needed before doing math.
- Checking `if b != 0:` prevents `ZeroDivisionError`.
- `range(1, n + 1)` is required to include `n`, and `range(start, stop, step)` lets you count by steps (such as even numbers with `step = 2`).
- `while` loops need their controlling variable updated inside the loop so they eventually stop.

## Proof Links

- [proofs/day2_setup_check.txt](proofs/day2_setup_check.txt) — Real terminal output for `python --version`, `git --version`, Git user config, and `code --version`
- [proofs/day3_output.txt](proofs/day3_output.txt) — Real outputs from running all three Day 3 scripts (including divide-by-zero test)
- [proofs/day4_output.txt](proofs/day4_output.txt) — Real outputs from running all five Day 4 exercises

## Screenshots Still to Add

Take these screenshots manually and save them inside `proofs/`:
1. `proofs/day2_versions.png` — Terminal showing Python, Git, and VS Code versions
2. `proofs/day3_run.png` — Terminal showing Day 3 programs running
3. `proofs/day4_run.png` — Terminal showing Day 4 exercises running
4. `proofs/github_repo.png` — GitHub repository page after push
