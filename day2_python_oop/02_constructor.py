class Book:
    def __init__(self, title: str, author: str, pages: int):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"Book(title={self.title}, author={self.author}, pages={self.pages})"

book1 = Book(title='Python Basics', author='Guido', pages=250)
book2 = Book(title='Machine Learning', author='Andrew', pages=400)

print(book1)
print(book2)
print(book1.title)
print(book2.pages)