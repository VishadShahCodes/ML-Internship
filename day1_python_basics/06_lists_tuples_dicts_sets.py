fruits = ['apple', 'banana', 'mango']
fruits.append('orange')
fruits.remove('banana')
print(fruits)
print(fruits[0])
print(len(fruits))

point = (10, 20)
print(f"point={point}, x={point[0]}, y={point[1]}")

student = {'name': 'Vishad', 'age': 20, 'course': 'ML'}
student['city'] = 'Mumbai'
print(student)
for key, value in student.items():
    print(f"{key}={value}")

numbers = {1, 2, 2, 3, 3, 3}
a = {1, 2, 3}
b = {3, 4, 5}
print(numbers)
print(f"union={a | b}")
print(f"intersection={a & b}")

scores = [78, 92, 65, 88, 70]
print(f"sum={sum(scores)}, max={max(scores)}, min={min(scores)}")
print(f"average={sum(scores) / len(scores)}")
print(f"sorted={sorted(scores)}")