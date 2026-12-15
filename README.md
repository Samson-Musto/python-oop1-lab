# Bookstore - Object Oriented Programming Lab

## Project Description

This project demonstrates Object-Oriented Programming (OOP) in Python by creating two classes: `Book` and `Coffee`.

The classes model items that could be found in a bookstore and demonstrate constructors, instance attributes, properties, setters, validation, and methods.

## Features

### Book Class

- Creates a book using a title and page count.
- Validates that the page count is an integer.
- Uses a property and setter to manage the page count.
- Provides a `turn_page()` method.

### Coffee Class

- Creates coffee using a size and price.
- Accepts only Small, Medium, or Large sizes.
- Uses a property and setter to validate the size.
- Provides a `tip()` method that displays a message and increases the price by 1.

## Project Structure

```text
python-oop1-lab/
├── lib/
│   ├── book.py
│   ├── coffee.py
│   └── testing/
│       ├── book_test.py
│       └── coffee_test.py
├── screenshots/
│   └── bookstore-tests.png
├── README.md
├── Pipfile
└── Pipfile.lock
```

## Requirements

- Python 3.8.13
- Pipenv
- Pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/Samson-Musto/python-oop1-lab.git
```

Move into the project directory:

```bash
cd python-oop1-lab
```

Install dependencies:

```bash
pipenv install
```

## Running Tests

Run all tests:

```bash
pipenv run python -m pytest lib/testing/
```

Run Book tests:

```bash
pipenv run python -m pytest lib/testing/book_test.py
```

Run Coffee tests:

```bash
pipenv run python -m pytest lib/testing/coffee_test.py
```

## Test Results

All 7 tests passed successfully.

![Bookstore test results](screenshots/bookstore-tests.png)

## Author

Samson Musto


