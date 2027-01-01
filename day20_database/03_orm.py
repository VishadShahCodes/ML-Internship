from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from models import Student, engine


def show_students(session: Session, title: str) -> None:
    print(title)
    for student in session.scalars(select(Student)):
        print(student.id, student.name, student.marks, student.email)


with Session(engine) as session:
    session.execute(delete(Student))

    session.add(Student(name='Vishad', marks=92, email='vishad@example.com'))
    session.add(Student(name='Asha', marks=85))
    session.commit()
    show_students(session, 'After adding:')

    asha = session.scalar(select(Student).where(Student.name == 'Asha'))
    asha.marks = 90
    session.commit()
    show_students(session, 'After updating Asha:')

    session.delete(asha)
    session.commit()
    show_students(session, 'After deleting Asha:')
