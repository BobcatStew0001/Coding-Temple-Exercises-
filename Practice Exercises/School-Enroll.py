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
student_courses = Table(
    "student_courses",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id",  Integer, ForeignKey("courses.id"),  primary_key=True),
)


# ── TODO: Implement the Department model ──────────────────────────────────────
# Table name: "departments"
# Columns:
#   id   — Integer, primary key
#   name — String, required, unique
# Relationship: one department -> many teachers
class Department(Base):
    __tablename__ = "departments"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    teachers: Mapped[List["Teacher"]] = relationship(back_populates="department")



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
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"))
    department: Mapped["Department"] = relationship(back_populates="teachers")
    courses: Mapped[List["Course"]] = relationship(back_populates="teacher")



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
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    teacher_id: Mapped[int] = mapped_column(ForeignKey("teachers.id"))
    teacher: Mapped["Teacher"] = relationship(back_populates="courses")
    students: Mapped[List["Student"]] = relationship(secondary=student_courses, back_populates="courses")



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
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    courses: Mapped[List["Course"]] = relationship(secondary=student_courses, back_populates="students")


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

        # Enroll students via the many-to-many relationship
        # (SQLAlchemy writes the student_courses rows for us)
        s1.courses.extend([c1, c3, c4])
        s2.courses.extend([c1, c2])
        s3.courses.extend([c1, c5])
        s4.courses.extend([c1, c4, c5])
        s5.courses.extend([c2, c3])
        s6.courses.append(c4)
        session.commit()

    with Session(engine) as session:
        # ── Demo 1: each department and its teachers ────────────────────────
        print("=== Departments and Teachers ===")
        for dept in session.scalars(select(Department).order_by(Department.name)):
            names = ", ".join(t.name for t in dept.teachers) or "(none)"
            print(f"{dept.name}: {names}")
        print()

        # ── Demo 2: each teacher and the courses they teach ─────────────────
        print("=== Teachers and Their Courses ===")
        for teacher in session.scalars(select(Teacher).order_by(Teacher.name)):
            titles = ", ".join(c.title for c in teacher.courses) or "(none)"
            print(f"{teacher.name} ({teacher.department.name}): {titles}")
        print()

        # ── Demo 3: each course with its enrolled students ──────────────────
        print("=== Courses and Enrolled Students ===")
        for course in session.scalars(select(Course).order_by(Course.title)):
            names = ", ".join(s.name for s in course.students) or "(none)"
            print(f"{course.title} [{course.teacher.name}]: {names}")
        print()

        # ── Demo 4: each student and the courses they're enrolled in ────────
        print("=== Students and Their Courses ===")
        for student in session.scalars(select(Student).order_by(Student.name)):
            titles = ", ".join(c.title for c in student.courses) or "(none)"
            print(f"{student.name} <{student.email}>: {titles}")
        print()

        # ── Demo 5: any course with more than 3 students ────────────────────
        print("=== Courses With More Than 3 Students ===")
        popular = [c for c in session.scalars(select(Course)) if len(c.students) > 3]
        for course in popular:
            print(f"{course.title}: {len(course.students)} students")
        if not popular:
            print("(none)")
        print()