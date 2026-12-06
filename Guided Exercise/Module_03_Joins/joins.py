import sqlite3

connection = sqlite3.connect(":memory:")
cursor = connection.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

# Students table
cursor.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
""")

# Courses table
cursor.execute("""
    CREATE TABLE courses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        instructor TEXT NOT NULL,
        credits INTEGER NOT NULL
    )
""")

# Enrollments table — connects students to courses
cursor.execute("""
    CREATE TABLE enrollments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        course_id INTEGER NOT NULL,
        grade TEXT,
        FOREIGN KEY (student_id) REFERENCES students(id),
        FOREIGN KEY (course_id) REFERENCES courses(id)
    )
""")
# Add Students
students = [
    ("Alice Park", "alice@school.edu"),
    ("Bob Martinez", "bob@school.edu"),
    ("Carol Zhang", "carol@school.edu"),
    ("David Okafor", "david@school.edu"),  # Won't enroll in anything
]
cursor.executemany(
    "INSERT INTO students (name, email) VALUES (?, ?)", students
)

# Add courses
courses = [
    ("Intro to Python", "Dr. Smith", 3),
    ("Database Systems", "Dr. Johnson", 4),
    ("Web Development", "Dr. Lee", 3),
]
cursor.executemany(
    "INSERT INTO courses (title, instructor, credits) VALUES (?, ?, ?)", courses
)

# Add enrollments
enrollments = [
    (1, 1, "A"),     # Alice in Intro to Python, grade A
    (1, 2, "B+"),    # Alice in Database Systems, grade B+
    (2, 1, "B"),     # Bob in Intro to Python, grade B
    (2, 3, "A-"),    # Bob in Web Development, grade A-
    (3, 2, None),    # Carol in Database Systems, no grade yet
]
cursor.executemany(
    "INSERT INTO enrollments (student_id, course_id, grade) VALUES (?, ?, ?)",
    enrollments
)

connection.commit()

print("n===Student Enrollment (Inner Join)===")

cursor.execute("""
    SELECT s.name, c.title, e.grade
    FROM enrollments e INNER JOIN students s ON e.student_id = s.id
    INNER JOIN courses c ON e.course_id = c.id
    ORDER BY s.name, c.title""")

for row in cursor.fetchall():
    grade = row[2] if row[2] else "Not Graded"
    print(f"   {row[0]} - {row[1]}: {grade}")

print("\n===All Students w/ Enrollment Status (Left Join)=== ")

cursor.execute("""
    SELECT s.name, c.title
    FROM  students s 
    LEFT JOIN enrollments e ON s.id = e.student_id
    LEFT JOIN courses c ON e.course_id = c.id
    ORDER BY s.name
    """)

for row in cursor.fetchall():
    course = row[1] if row[1] else "Not Enrolled in Any Course"
    print(f"   {row[0]} - {course}")


print("\n===Students not enrolled in any course=== ")
cursor.execute("""
    SELECT s.name, s.email
    FROM students s 
    LEFT JOIN enrollments e ON s.id = e.student_id
    WHERE e.id IS NULL
    """)

for row in cursor.fetchall():
    print(f"   {row[0]} ({row[1]})")

print("\n===Students per Course=== ")
cursor.execute("""
    SELECT c.title, COUNT(e.student_id) AS student_count
    FROM courses c 
    LEFT JOIN enrollments e ON c.id = e.course_id
    GROUP BY c.id, c.title
    ORDER BY student_count DESC
    """)

for row in cursor.fetchall():
    print(f"   {row[0]}: ({row[1]} students(s))")