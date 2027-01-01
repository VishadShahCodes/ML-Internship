# Python Branch

Python practice programs from my ML internship.

## Day 1 - Python Basics
Folder: [day1_python_basics](day1_python_basics)

| File | Topic |
|---|---|
| `01_variables.py` | Variables, data types, type conversion |
| `02_input_output.py` | `input()` and `print()` |
| `03_calculator.py` | Arithmetic, comparison and logical operators |
| `04_grade_checker.py` | `if`, `elif`, `else` |
| `05_loops.py` | `for`, `while`, `break`, `continue` |
| `06_lists_tuples_dicts_sets.py` | Lists, tuples, dictionaries, sets |
| `07_functions.py` | Functions, return values, default arguments |
| `08_oop.py` | Classes and inheritance |
| `09_error_handling.py` | `try`, `except` |
| `10_file_handling.py` | Writing and reading a text file |

## Day 2 - Python OOP
Folder: [day2_python_oop](day2_python_oop)

| File | Topic |
|---|---|
| `01_class_and_object.py` | Class and object |
| `02_constructor.py` | `__init__` and `__str__` |
| `03_inheritance.py` | Inheritance and `super()` |
| `04_encapsulation.py` | Private variables |
| `05_polymorphism.py` | Same method, different behaviour |
| `06_abstraction.py` | `ABC` and `@abstractmethod` |
| `07_exception_handling.py` | `try`, `except`, `else`, `finally`, `raise` |
| `08_file_handling.py` | Read, write and append modes |
| `new.py` | Multiple inheritance |

## Day 18 - Async and Logging
Folder: [day18_async_logging](day18_async_logging)

Run: `python main.py`

| File | Topic |
|---|---|
| `main.py` | Runs both tasks together with `asyncio.gather()` |
| `app/logger.py` | Logging to the screen and to `app.log` |
| `app/tasks.py` | Two async functions: make tea and make toast |

## Day 20 - Database
Folder: [day20_database](day20_database)

Install: `pip install sqlalchemy alembic`

Run inside the folder: `python -m alembic upgrade head`, then `python 03_orm.py`

| File | Topic |
|---|---|
| `01_connection.py` | Connect to SQLite, create a table, insert, commit, read |
| `02_sql_injection.py` | Unsafe query and safe query |
| `03_orm.py` | Add, read, update and delete with SQLAlchemy |
| `models.py` | `Student` class for the `students` table |
| `alembic/env.py` | Connects Alembic to the database and the models |
| `alembic/versions` | Two migrations: create the table, add an email column |

## Notes
- [GIT_COMMANDS.md](GIT_COMMANDS.md) - Git commands for branches, pull, stash, naming and commit messages
