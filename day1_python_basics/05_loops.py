def table(num: int):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

def countdown(start: int):
    while start > 0:
        print(start)
        start -= 1
    print('Go!')

def even_numbers(limit: int):
    for i in range(1, limit + 1):
        if i % 2 != 0:
            continue
        print(i)

def first_divisible(start: int, by: int):
    n = start
    while True:
        if n % by == 0:
            return n
        n += 1

table(num=7)
countdown(start=5)
even_numbers(limit=10)
print(f"first number from 21 divisible by 7: {first_divisible(start=21, by=7)}")