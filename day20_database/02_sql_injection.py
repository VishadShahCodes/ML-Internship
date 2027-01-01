import sqlite3


connection = sqlite3.connect(':memory:')
cursor = connection.cursor()

cursor.execute('CREATE TABLE students (name TEXT, marks INTEGER)')
cursor.execute('INSERT INTO students VALUES (?, ?)', ('Vishad', 92))
cursor.execute('INSERT INTO students VALUES (?, ?)', ('Asha', 85))
connection.commit()

user_input = "abc' OR '1'='1"

unsafe_query = f"SELECT * FROM students WHERE name = '{user_input}'"
print('Unsafe query:', unsafe_query)
print('Unsafe result:', cursor.execute(unsafe_query).fetchall())

safe_query = 'SELECT * FROM students WHERE name = ?'
print('Safe query:', safe_query)
print('Safe result:', cursor.execute(safe_query, (user_input,)).fetchall())

connection.close()
