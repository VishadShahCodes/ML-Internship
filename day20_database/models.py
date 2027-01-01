from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


DATABASE_FILE = Path(__file__).parent / 'students.db'
engine = create_engine(f"sqlite:///{DATABASE_FILE}")


class Base(DeclarativeBase):
    pass


class Student(Base):
    __tablename__ = 'students'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    marks: Mapped[int]
    email: Mapped[str | None]
