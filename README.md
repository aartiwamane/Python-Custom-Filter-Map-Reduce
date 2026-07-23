# Python-Custom-Filter-Map-Reduce
A custom implementation of Python's Filter, Map, and Reduce functions with input validation, demonstrating higher-order functions, functional programming, iterables, and modular Python programming.
## Overview

This project demonstrates a custom implementation of Python's built-in **Filter**, **Map**, and **Reduce** functions from scratch. It is designed to help understand the internal working of higher-order functions and functional programming concepts in Python.

---

## Features

- Custom `FilterX()` implementation
- Custom `MapX()` implementation
- Custom `ReduceX()` implementation
- Input validation using `callable()` and `iter()`
- Modular code structure
- Lambda function support
- User-friendly demonstration program

---

## Technologies Used

- Python 3.x

---

##Project Structure

```
Python-Custom-Filter-Map-Reduce/
│
├── functional_utils.py      # Custom Filter, Map & Reduce functions
├── main.py      # Driver program
└── README.md
```

---

##How It Works

### FilterX()

Returns only those elements that satisfy a given condition.

Example:

```python
filtered = FilterX(ChkEven, numbers)
```

---

### MapX()

Applies a function to every element in an iterable.

Example:

```python
mapped = MapX(Square, filtered)
```

---

### ReduceX()

Reduces an iterable into a single value using an accumulator function.

Example:

```python
reduced = ReduceX(Summation, mapped)
```

---

## Concepts Covered

- Functional Programming
- Higher-Order Functions
- Lambda Functions
- Iterables
- Iterators
- Input Validation
- Modular Programming
- Error Handling

---

## Sample Output

```
Input Data : [12, 23, 34, 45, 56]

After Filter : [12, 34, 56]

After Map : [144, 1156, 3136]

After Reduce : 4436
```

---

##  Author

**Aarti Wamane**
