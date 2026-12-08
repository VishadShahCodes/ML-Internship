# ML Internship

My ML internship journey, from Python and data analysis basics
to training and evaluating real machine learning models.

## Tools
- Git
- Python
- pandas
- scikit-learn
- PyTorch

## Daily Log

### Day 1 - 7 December 2026

#### Git and GitHub

Concepts:
- Git: a version control tool that saves versions (commits) of my code
- GitHub: a website that stores repositories online
- Repository: a project folder tracked by Git
- Commit: one saved version, with a message describing the change
- Branch: a separate line of work, so changes don't affect main
- Push / Pull: upload commits to GitHub / download new commits from GitHub
- Pull Request: asking others to review a branch before it is merged into main

Commands:
| Command | What it does |
|---|---|
| `git clone <url>` | Download a repository from GitHub |
| `git config --global user.name` / `user.email` | Set my name and email for commits |
| `git status` | Show which files changed |
| `git add .` | Stage all changes for the next commit |
| `git commit -m "message"` | Save a version with a message |
| `git push` | Upload commits to GitHub |
| `git rm <file>` | Delete a file and stage the deletion |
| `git restore <file>` | Restore a file from the last commit |

Workflow:
```
edit files -> git add . -> git commit -m "message" -> git push
```

Also learned:
- Writing a README in Markdown
- Using the Source Control panel in VS Code
- Not putting passwords, API keys or company data in a public repository

#### Python Basics
- Variables and data types (int, float, str, bool)
- Input and output (`input()`, `print()`)
- Operators (arithmetic, comparison, logical)
- Conditional statements (`if`, `elif`, `else`)
- Loops (`for`, `while`, `break`, `continue`)
- Lists, tuples, dictionaries and sets
- Functions (parameters, return values, default arguments)
- OOP: classes, objects, constructors, inheritance, encapsulation and polymorphism
- Error handling (`try`, `except`)
- File handling

Code: `day1_python_basics/`

### Day 2 - 8 December 2026

#### Git Branches

Concepts:
- Branches keep different kinds of work separate
- Branch naming: lowercase with hyphens, with a prefix like `feature/`, `fix/` or `docs/`
- Commit messages: start with a verb (Add, Fix, Update, Remove) and keep them short
- Stash: save unfinished work without committing it

Commands:
| Command | What it does |
|---|---|
| `git branch` | List branches |
| `git switch -c <name>` | Create a new branch and move to it |
| `git switch <name>` | Move to an existing branch |
| `git push -u origin <name>` | Upload a new branch to GitHub |
| `git pull` | Download the latest changes for the current branch |
| `git stash` / `git stash pop` | Save unfinished changes / bring them back |

Branches in this repository:
| Branch | Used for |
|---|---|
| `main` | README and overview |
| `python` | Python practice programs |
| `machine-learning` | Machine learning work |

Notes: `GIT_COMMANDS.md`

#### Python OOP
- Class and object
- Constructor (`__init__`) and `__str__`
- Inheritance and `super()`
- Encapsulation (private variables with `__`)
- Polymorphism
- Abstraction (`ABC` and `@abstractmethod`)

#### Exception Handling
- `try`, `except`, `else`, `finally`
- Handling specific errors (`ValueError`, `ZeroDivisionError`, `TypeError`, `AttributeError`, `FileNotFoundError`)
- Raising errors with `raise`

#### File Handling
- Opening files with `open()` and `with`
- File modes: read (`r`), write (`w`), append (`a`)
- Reading a whole file and reading line by line
- Writing and appending to a file

Code: `day2_python_oop/`
