def get_grade(marks: int):
    if marks < 0 or marks > 100:
        return 'Invalid'
    elif marks >= 90:
        return 'A'
    elif marks >= 75:
        return 'B'
    elif marks >= 50:
        return 'C'
    else:
        return 'F'

def even_or_odd(number: int):
    if number % 2 == 0:
        return 'even'
    else:
        return 'odd'

marks = int(input('Enter your marks (0-100): '))
print(f"Grade: {get_grade(marks=marks)}")
print(f"{marks} is {even_or_odd(number=marks)}")