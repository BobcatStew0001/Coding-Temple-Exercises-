Exercise: School Enrollment System
Module 3 | Lesson 8 | ~35 min

Objective:
  Build a school database with both a one-to-many relationship
  (Department -> Teacher -> Course) and a many-to-many relationship
  (Course <-> Student), using SQLAlchemy's relationship() and an
  association table.
"""

from sqlalchemy import (
    create_engine, String, Integer, ForeignKey, Table, Column, select
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
from typing import List

engine = create_engine("sqlite:///:memory:", echo=False)


class Base(DeclarativeBase):
    pass


# ── TODO: Uncomment and complete the association table ────────────────────────
# This table links students to courses (many-to-many).
# It has no extra columns — just two foreign keys, both part of the PK.
#
# student_courses = Table(
#     "student_courses",
#     Base.metadata,
#     Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
#     Column("course_id",  Integer, ForeignKey("courses.id"),  primary_key=True),
# )


# ── TODO: Implement the Department model ──────────────────────────────────────
# Table name: "departments"
# Columns:
#   id   — Integer, primary key
#   name — String, required, unique
# Relationship: one department -> many teachers
class Department(Base):
    __tablename__ = "departments"
    # TODO: id, name columns
    # TODO: relationship to Teacher (back_populates="department")
    pass


# ── TODO: Implement the Teacher model ─────────────────────────────────────────
# Table name: "teachers"
# Columns:
#   id            — Integer, primary key
#   name          — String, required
#   department_id — Integer, ForeignKey("departments.id")
# Relationships:
#   department (many-to-one, back_populates="teachers")
#   courses    (one-to-many, back_populates="teacher")
class Teacher(Base):
    __tablename__ = "teachers"
    # TODO: columns and relationships
    pass


# ── TODO: Implement the Course model ──────────────────────────────────────────
# Table name: "courses"
# Columns:
#   id         — Integer, primary key
#   title      — String, required
#   teacher_id — Integer, ForeignKey("teachers.id")
# Relationships:
#   teacher  (many-to-one, back_populates="courses")
#   students (many-to-many via student_courses, back_populates="courses")
class Course(Base):
    __tablename__ = "courses"
    # TODO: columns and relationships
    # TODO: students = relationship("Student", secondary=student_courses, back_populates="courses")
    pass


# ── TODO: Implement the Student model ─────────────────────────────────────────
# Table name: "students"
# Columns:
#   id    — Integer, primary key
#   name  — String, required
#   email — String, unique, required
# Relationship:
#   courses (many-to-many via student_courses, back_populates="students")
class Student(Base):
    __tablename__ = "students"
    # TODO: columns and relationships
    pass


# ── Test block ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        # ── Seed: 2+ departments, 4+ teachers, 5+ courses ────────────────────
        cs   = Department(name="Computer Science")
        math = Department(name="Mathematics")
        session.add_all([cs, math])
        session.flush()

        t1 = Teacher(name="Dr. Alice Park",   department_id=cs.id)
        t2 = Teacher(name="Prof. Bob Chen",   department_id=cs.id)
        t3 = Teacher(name="Dr. Carol White",  department_id=math.id)
        t4 = Teacher(name="Prof. Dan Rivera", department_id=math.id)
        session.add_all([t1, t2, t3, t4])
        session.flush()

        c1 = Course(title="Intro to Python", teacher_id=t1.id)
        c2 = Course(title="Data Structures",  teacher_id=t1.id)
        c3 = Course(title="Web Development",  teacher_id=t2.id)
        c4 = Course(title="Calculus I",       teacher_id=t3.id)
        c5 = Course(title="Linear Algebra",   teacher_id=t4.id)
        session.add_all([c1, c2, c3, c4, c5])
        session.flush()

        # ── Seed: 6+ students with various enrollments ───────────────────────
        s1 = Student(name="Zoe Adams",   email="zoe@school.edu")
        s2 = Student(name="Raj Patel",   email="raj@school.edu")
        s3 = Student(name="Nina Brown",  email="nina@school.edu")
        s4 = Student(name="Marco Diaz",  email="marco@school.edu")
        s5 = Student(name="Yuki Tanaka", email="yuki@school.edu")
        s6 = Student(name="Olu Okafor",  email="olu@school.edu")
        session.add_all([s1, s2, s3, s4, s5, s6])
        session.flush()

        # TODO: enroll students in courses using the relationship
        # Example: s1.courses.append(c1)
        session.commit()

    # ── Demo 1: each department and its teachers ────────────────────────────
    print("=== Departments and Teachers ===")
    # TODO: query all departments and print each one with its teachers
    print()

    # ── Demo 2: each teacher and the courses they teach ─────────────────────
    print("=== Teachers and Their Courses ===")
    # TODO: query all teachers and print each one with the courses they teach
    print()

    # ── Demo 3: each course with its enrolled students ──────────────────────
    print("=== Courses and Enrolled Students ===")
    # TODO: query all courses and print each one with its students
    print()

    # ── Demo 4: each student and the courses they're enrolled in ────────────
    print("=== Students and Their Courses ===")
    # TODO: query all students and print each one with their courses
    print()

    # ── Demo 5: any course with more than 3 students ────────────────────────
    print("=== Courses With More Than 3 Students ===")
    # TODO: hint - course.students is already a Python list, so len() works.
    # No need for func.count() / group_by() here.
    print()