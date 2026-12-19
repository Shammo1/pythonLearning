# Module 2 - Lesson 5: Mini calculator

## Goal

Combine loops, conditions, functions, and exception handling in a small
calculator. It should keep running until the user enters `q`.

## Your exercise

Complete `practice_05_mini_calculator.py`:

1. Reuse `get_number()` from `practice_04_safe_division.py`.
2. Keep asking for an operation (`+`, `-`, `*`, `/`) or `q` to quit.
3. If the operation is not supported, print a message and ask again.
4. Ask for two numbers, then calculate the selected operation.
5. Catch `ZeroDivisionError` for division by zero.
6. Print the result and continue to the next operation.

Try `+` with `7` and `5`, then `/` with `8` and `0`, then enter `q`.
