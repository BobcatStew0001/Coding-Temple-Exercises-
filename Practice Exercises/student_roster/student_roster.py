import sqlite3

connection = sqlite3.connect('student.db')
connection.execute("PRAGMA foreign_keys = ON")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS student(id INTEGER PRIMARY KEY AUTOINCREMENT, 
    name TEXT NOT NULL, grade INTEGER NOT NULL, gpa REAL)""")

def add_student(name, grade, gpa):
    """Add a student to the database"""
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO student(name, grade, gpa) VALUES(?, ?, ?)""",(name,grade,gpa))
    connection.commit()
    cursor.close()

cursor = connection.cursor()
cursor.execute("""SELECT COUNT(*) FROM student""")
student_count = cursor.fetchone()[0]
cursor.close()

if student_count == 0:
    add_student("Tommy Tuffknuckles", 91, 3.8)
    add_student("Billy Smith", 89, 3.5)
    add_student("Adele Johnson", 98, 4.0)
    add_student("Mary Shelley", 97, 3.7)
    add_student("Dean Cane", 98, 4.0)
    add_student("Michael Corleone", 97, 3.7)
    add_student("Annette Wilkes", 78, 3.0)

def get_all_students():
    """Return a list of all students in the database"""
    cursor = connection.cursor()
    cursor.execute("""SELECT * FROM student""")
    rows = cursor.fetchall()
    cursor.close()
    return rows

print(get_all_students())

def get_student_by_id(id):
    """Return a student by id"""
    cursor = connection.cursor()
    cursor.execute("""SELECT * FROM student WHERE id = ?""", (id,))
    row = cursor.fetchone()
    cursor.close()
    return row

print(get_student_by_id(5))


def update_student_gpa(id, new_gpa):
    """Update a students gpa"""
    cursor = connection.cursor()
    cursor.execute("""UPDATE student SET gpa = ? WHERE id = ?""", (new_gpa, id))
    connection.commit()
    cursor.close()

update_student_gpa(2, 4.0)


def delete_student(id):
    """Remove a student from the database"""
    cursor = connection.cursor()
    cursor.execute("""DELETE FROM student WHERE id = ?""", (id,))
    connection.commit()
    cursor.close()
delete_student(7)

print(get_all_students())

