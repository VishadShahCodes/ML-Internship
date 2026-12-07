def calculate(a: float, b: float):
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    print(f"{a} / {b} = {a / b}")
    print(f"{a} // {b} = {a // b}")
    print(f"{a} % {b} = {a % b}")
    print(f"{a} ** {b} = {a ** b}")

def compare(a: float, b: float):
    print(f"a > b: {a > b}")
    print(f"a == b: {a == b}")
    print(f"both positive: {a > 0 and b > 0}")
    print(f"any negative: {a < 0 or b < 0}")

a = float(input('Enter first number: '))
b = float(input('Enter second number: '))
calculate(a=a, b=b)
compare(a=a, b=b)