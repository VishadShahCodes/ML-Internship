def divide(a: int, b: int):
    try:
        result = a / b
    except ZeroDivisionError:
        return 'Error: cannot divide by zero'
    else:
        return f"{a} / {b} = {result}"
    finally:
        print('divide() finished')

try:
    a = int(input('Enter a number: '))
    b = int(input('Enter another number: '))
    print(divide(a=a, b=b))
except ValueError:
    print('Error: please enter numbers only')