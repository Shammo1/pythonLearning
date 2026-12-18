# Python Learning Progress

**Date:** 2026-12-18  
**Current level:** Some Python basics  
**Topic:** Loops (`for`, `while`, `continue`, and nested loops)

## What I learned

- A `for` loop repeats over items or values from `range()`.
- `range()` excludes its stop value. For example, `range(1, 5)` gives `1, 2, 3, 4`.
- A `while` loop repeats while its condition is true; update the condition's variables to avoid an infinite loop.
- `continue` skips the current iteration.
- In nested loops, the inner loop completes once for each iteration of the outer loop.
- `print(..., end="")` keeps output on the same line; a separate `print()` starts a new line.

## Practice completed

### Even numbers with `continue`

**Question:** Print the even numbers from 1 through 20 using a `for` loop, `range()`, and `continue`.

```python
for number in range(1, 21):
    if number % 2 != 0:
        continue
    print(number)
```

**Output:**

```text
2
4
6
8
10
12
14
16
18
20
```

### A 3-by-3 star grid

**Question:** Use nested loops to print three rows of three stars.

```python
for row in range(3):
    for column in range(3):
        print("*", end="")
    print()
```

**Output:**

```text
***
***
***
```

### Star triangle

**Question:** Print rows containing one, two, three, and four stars.

```python
for row in range(1, 5):
    for column in range(row):
        print("*", end="")
    print()
```

**Output:**

```text
*
**
***
****
```

### Number triangle

**Question:** Print the numbers from 1 up to the row number on each row.

```python
for row in range(1, 5):
    for column in range(1, row + 1):
        print(column, end="")
    print()
```

**Output:**

```text
1
12
123
1234
```

## Example reviewed

### Multiplication grid

**Question:** Use nested loops to print the products for numbers 1 through 3.

```python
for row in range(1, 4):
    for column in range(1, 4):
        print(row * column, end=" ")
    print()
```

**Output:**

```text
1 2 3
2 4 6
3 6 9
```

## Still to practice

Write a `while` loop that prints 5 down to 1, then prints `Go!`.
