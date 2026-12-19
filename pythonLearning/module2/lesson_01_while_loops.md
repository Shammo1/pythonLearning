# Module 2 - Lesson 1: `while` loops

## Goal

Write a countdown that prints `5`, `4`, `3`, `2`, `1`, and then `Go!`.

## How a `while` loop works

A `while` loop repeats its indented body as long as its condition is true:

```python
while condition:
    # repeated work
```

For a countdown, keep a number, print it while it is at least 1, and subtract 1
each time through the loop. Updating the number matters: without it, the
condition can stay true forever and the loop never ends.

## Your exercise

Open `practice_01_countdown.py` and complete `countdown(start)`:

1. Use a `while` loop to print from `start` down through `1`.
2. Print `Go!` after the loop finishes.
3. Run it with `start` values `5`, `3`, and `1` to check that it is not
   hard-coded for only one starting number.

Expected output for `countdown(3)`:

```text
3
2
1
Go!
```

Hint: after printing the current number, decrease it by one.

When you finish, share your code or output. The next step is to check it
together and then add safe input handling.
