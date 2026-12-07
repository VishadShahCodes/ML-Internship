def greet(name: str, message: str = 'Welcome to the internship'):
    return f"Hello {name}! {message}"

def add(a: int, b: int):
    return a + b

def area(length: float, width: float):
    return length * width

def is_even(n: int):
    return n % 2 == 0

def average(numbers: list):
    return sum(numbers) / len(numbers)

print(greet(name='Vishad'))
print(greet(name='Rahul', message='Good morning'))
print(add(a=5, b=3))
print(area(length=4, width=6))
print(is_even(n=10))
print(is_even(n=7))
print(average(numbers=[80, 90, 70]))