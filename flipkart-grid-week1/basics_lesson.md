# Flipkart GRID Week 1: Python Basics

## Variables

A variable is a name that refers to a value. `=` assigns a value to a name.

```python
product_name = "Notebook"
quantity = 3
unit_price = 2.5
is_available = True
```

## Data types

- `str`: text, written in quotes
- `int`: a whole number
- `float`: a number with a decimal part
- `bool`: `True` or `False`

## Input and output

`print()` displays information. `input()` asks the person running the program to type something. The result of `input()` is always a `str`, so convert it before doing arithmetic.

```python
typed_quantity = input("Enter a quantity: ")
quantity = int(typed_quantity)
print("Quantity:", quantity)
```

Use `int()` for whole numbers and `float()` for decimal numbers. If you enter something that cannot be converted to the chosen number type, Python reports an error; later, you can learn to validate input before converting it.

## Before the exercises

Each exercise file contains its prompt, a hint, and a reference implementation. Before running it, predict what it will do. Then run one file at a time with Python, explain each line in your own words, and try changing an input or value to see how the behavior changes.