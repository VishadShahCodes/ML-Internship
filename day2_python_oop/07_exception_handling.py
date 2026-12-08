class Student:
    def __init__(self, name: str, marks: int):
        if marks < 0 or marks > 100:
            raise ValueError(f"marks must be between 0 and 100, got {marks}")
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"Student(name={self.name}, marks={self.marks})"

def divide(a: float, b: float):
    try:
        result = a / b
    except ZeroDivisionError:
        return 'Error: cannot divide by zero'
    else:
        return f"{a} / {b} = {result}"
    finally:
        print('divide() finished')

print(divide(a=10, b=2))
print(divide(a=10, b=0))

try:
    number = int('abc')
except ValueError:
    print('ValueError: abc is not a number')

try:
    total = 'age: ' + 20
except TypeError:
    print('TypeError: cannot add str and int')

try:
    print(Student(name='Vishad', marks=92).city)
except AttributeError:
    print('AttributeError: Student has no city')

try:
    file = open('missing_file.txt', 'r')
except FileNotFoundError:
    print('FileNotFoundError: missing_file.txt does not exist')

try:
    vishad = Student(name='Vishad', marks=92)
    print(vishad)
    rahul = Student(name='Rahul', marks=150)
    print(rahul)
except ValueError as error:
    print(f"ValueError: {error}")