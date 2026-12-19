# Module 2 - Lesson 2: Safe input

## Goal

Ask the user for a positive whole number. Keep asking until they enter a
valid one, then display it.

## Two important ideas

- `input()` always gives you text, even when the user types digits.
- `int(text)` converts whole-number text to an integer, but raises
  `ValueError` if the text is not a whole number.

Use `try` and `except ValueError` around the conversion so invalid text does
not crash the program. Use a loop to ask again. A number must also be greater
than zero for this exercise.

## Your exercise

Complete `get_positive_start()` in `practice_02_safe_input.py`:

1. Ask for a positive whole number.
2. Convert the answer to an integer inside a `try` block.
3. If conversion raises `ValueError`, print a helpful message and ask again.
4. If the number is zero or negative, explain that it must be positive and
   ask again.
5. Return the number once it is valid.

Try these inputs in order: `hello`, `-2`, `0`, and `4`. The program should
reject the first three without crashing, then accept `4`.

Hint: `continue` starts the next loop iteration. `return` leaves the function
with the valid number.
