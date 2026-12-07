class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hi, I am {self.name} and I am {self.age} years old"

    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"

class Student(Person):
    def __init__(self, name: str, age: int, course: str):
        super().__init__(name, age)
        self.course = course
        self.__marks = 0

    def set_marks(self, marks: int):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print('Invalid marks')

    def get_marks(self):
        return self.__marks

    def introduce(self):
        return f"Hi, I am {self.name}, a student of {self.course}"

    def __str__(self):
        return f"Student(name={self.name}, age={self.age}, course={self.course})"

class Teacher(Person):
    def __init__(self, name: str, age: int, subject: str):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        return f"Hello, I am {self.name} and I teach {self.subject}"

    def __str__(self):
        return f"Teacher(name={self.name}, age={self.age}, subject={self.subject})"

amit = Person(name='Amit', age=40)
vishad = Student(name='Vishad', age=20, course='Machine Learning')
neha = Teacher(name='Neha', age=35, subject='Python')

vishad.set_marks(marks=92)
print(vishad.get_marks())
vishad.set_marks(marks=150)

for person in [amit, vishad, neha]:
    print(person)
    print(person.introduce())