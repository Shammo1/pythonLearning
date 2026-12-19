# Module 2 - Lesson 4: Safe division

## Goal

Make a small division calculator that handles invalid number input and
division by zero without crashing.

## Your exercise

Complete `practice_04_safe_division.py`:

1. In `get_number(prompt)`, convert the text to a number inside `try`.
2. Catch `ValueError`, print a helpful message, and use `continue` to ask
   again.
3. In `main()`, divide the first number by the second inside `try`.
4. Catch `ZeroDivisionError` and explain that division by zero is not allowed.
5. In the `else` block, print the result. `else` runs only when no exception
   happened.

Try entering `hello` for the first number, then `12` and `0`. It should ask
again after `hello`, then report the division-by-zero error. Finally try `12`
and `3`; the result should be `4.0`.
