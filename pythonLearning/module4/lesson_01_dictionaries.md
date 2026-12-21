# Module 4 - Dictionaries

**Goal:** Learn to store and work with related information using Python dictionaries.

## Learning path

1. Create dictionaries and access values by key.
2. Add, update, and remove entries.
3. Check keys and safely read optional values with `get()`.
4. Loop through keys, values, and key-value pairs.
5. Work with nested dictionaries and lists inside dictionaries.

## Lesson 1: Dictionary basics

A dictionary stores **key-value pairs**. Keys are labels used to look up values.

```python
student = {
    "name": "Maya",
    "age": 20,
}
```

Here, `"name"` and `"age"` are keys; `"Maya"` and `20` are their values.

### Read a value

```python
print(student["name"])  # Maya
print(student["age"])   # 20
```

The key must exist when using square brackets. `get()` is useful when a key may be missing:

```python
print(student.get("grade", "No grade yet"))
```

### Add or update a value

Assigning to a new key adds an entry. Assigning to an existing key updates it:

```python
student["grade"] = "A"  # Add
student["age"] = 21     # Update
```

### Check and remove entries

```python
if "name" in student:
    print("Name is available")

student.pop("grade")  # Remove the "grade" entry
```

### Loop through a dictionary

```python
for key, value in student.items():
    print(f"{key}: {value}")
```

`items()` gives each key and its value together.

## Practice 1: Dictionary basics

Completed `practice_01_dictionaries.py`, practicing reading, adding, updating, checking, removing, and looping through dictionary entries.

## Practice 2: Nested dictionaries

A nested dictionary stores a dictionary as the value for another dictionary key:

```python
students = {
    "student1": {"name": "Saam", "age": 22},
    "student2": {"name": "Maya", "age": 20},
}
```

Use two keys to access a value: the outer key selects a student, and the inner key selects that student's detail.

```python
print(students["student1"]["name"])  # Saam
```

Completed `practice_02_nested_dictionaries.py`:

1. Add a third student with a name and age.
2. Print the third student's name.
3. Update the second student's age.
4. Loop through the students and print each student's name and age.

## Lists stored in dictionaries

A dictionary value can be a list. Use the dictionary key to get the list, then use a list index or method:

```python
student = {
    "name": "Saam",
    "subjects": ["Physics", "Math", "Biology", "English"],
}

print(student["subjects"][1])  # Math
student["subjects"].append("Science")
```

Loop through the list stored under `"subjects"`:

```python
for subject in student["subjects"]:
    print(subject)
```

## Updating several entries with `update()`

`update()` adds new key-value pairs and replaces values for keys that already exist:

```python
student = {"name": "Saam", "age": 20}
student.update({"age": 21, "course": "Python"})
print(student)  # {'name': 'Saam', 'age': 21, 'course': 'Python'}
```

## Dictionary comprehensions

A dictionary comprehension builds a dictionary from an iterable. The general shape is:

```python
{key_expression: value_expression for item in iterable}
```

For example, map each number from 1 through 3 to its square:

```python
squares = {number: number * number for number in range(1, 4)}
print(squares)  # {1: 1, 2: 4, 3: 9}
```

Add an `if` condition to include only selected items:

```python
even_squares = {
    number: number * number
    for number in range(1, 6)
    if number % 2 == 0
}
print(even_squares)  # {2: 4, 4: 16}
```

## Final review

Completed `practice_03_dictionary_review.py`, combining nested dictionaries, updates, safe lookups, loops, and a dictionary comprehension.

**Progress:** Core dictionary topics and the review practice are complete.
