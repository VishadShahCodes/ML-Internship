import sqlite3


connection = sqlite3.connect('school.db')
cursor = connection.cursor()

cursor.execute('DROP TABLE IF EXISTS students')
cursor.execute('CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)')

cursor.execute('INSERT INTO students (name, marks) VALUES (?, ?)', ('Vishad', 92))
cursor.execute('INSERT INTO students (name, marks) VALUES (?, ?)', ('Asha', 85))
connection.commit()

cursor.execute('SELECT * FROM students')
for row in cursor.fetchall():
    print(row)

connection.close()
