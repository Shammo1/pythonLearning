# Module 3 - Lesson 1: Functions and scope

**Goal:** Practice defining functions, returning values, using parameters and `*args`, and understanding local and global scope.

## Session start

- **Date:** 2026-12-19
- **Topic:** Functions and scope
- **Status:** Core lesson completed

## Concepts

- A function is defined with `def`.
- Parameters receive values when the function is called.
- `return` sends a value back to the caller.
- `round(value, 2)` rounds a numeric value to two decimal places. Use `f"{value:.2f}"` to display two digits after the decimal point, including trailing zeros.
- Variables created inside a function are local to that function.
- Read-only access to a module-level variable is possible inside a function.
- Use `global` only when a function must update a module-level variable.
- `*args` collects extra positional arguments into a tuple.

## Your exercise

Complete `practice_01_functions_scope.py`.

Create a function that:

1. Adds a tax amount to a base price.
2. Uses a default tax rate of `0.05`.
3. Accepts extra adjustments with `*args`.
4. Returns the final price rounded to two decimal places.

The function should have this shape:

```python
def calculate_total(base_price, tax_rate=0.05, *adjustments):
    pass
```

## Session notes

- Implemented the adjustments loop with `for adjustment in adjustments`.
- Added tax to the adjusted price and rounded the returned result with `round(result, 2)`.
- Learned that `round()` affects the numeric value, while `:.2f` controls display formatting.
- A variable created inside a function is local. Return its value if it needs to be used outside the function.
- A function can read a global variable. Changing one requires `global`, but passing a value in and returning the updated value is usually clearer.

## Global variable examples

A function can read a global variable without declaring it:

```python
tax_rate = 0.05

def show_tax():
    print(tax_rate)

show_tax()  # 0.05
```

To reassign a global variable inside a function, declare it with `global`:

```python
count = 3

def increase():
    global count
    count += 1

increase()
print(count)  # 4
```

Usually, passing a value in and returning the updated value avoids changing global state:

```python
def increase(value):
    return value + 1

count = 3
count = increase(count)
print(count)  # 4
```

## Next practice

Finish and run `practice_01_functions_scope.py`. Expected results for its three example calls are `105.0`, `110.0`, and `110.25`.
