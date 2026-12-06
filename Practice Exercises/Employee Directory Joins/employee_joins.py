import sqlite3


# ── Step 2: In-memory database with three tables ──────────────────────────────
conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row          # access columns by name: row["name"]
cursor = conn.cursor()
conn.execute("PRAGMA foreign_keys = ON")  # SQLite ignores FOREIGN KEY rules unless this is on

conn.executescript("""
    CREATE TABLE departments (
        id       INTEGER PRIMARY KEY,
        name     TEXT NOT NULL,
        location TEXT NOT NULL
    );

    CREATE TABLE employees (
        id            INTEGER PRIMARY KEY,
        name          TEXT NOT NULL,
        role          TEXT NOT NULL,
        salary        REAL NOT NULL,
        department_id INTEGER,
        FOREIGN KEY (department_id) REFERENCES departments(id)
    );

    CREATE TABLE projects (
        id          INTEGER PRIMARY KEY,
        title       TEXT NOT NULL,
        employee_id INTEGER,              -- the project lead
        FOREIGN KEY (employee_id) REFERENCES employees(id)
    );

    
    INSERT INTO departments VALUES
      (1, 'Engineering', 'Austin'),
      (2, 'Marketing',   'Chicago'),
      (3, 'Sales',       'Denver'),
      (4, 'Legal',       'Boston');

    
    INSERT INTO employees VALUES
      (1, 'Priya Patel',     'Senior Engineer',     125000, 1),
      (2, 'Marcus Johnson',  'Software Engineer',    98000, 1),
      (3, 'Sofia Ramirez',   'DevOps Engineer',     105000, 1),
      (4, 'Liam O''Brien',   'QA Engineer',          82000, 1),
      (5, 'Hannah Kim',      'Marketing Manager',    92000, 2),
      (6, 'Jamal Wright',    'Content Strategist',   68000, 2),
      (7, 'Olivia Chen',     'Account Executive',    75000, 3),
      (8, 'Noah Fischer',    'Sales Manager',        95000, 3);

    
    INSERT INTO projects VALUES
      (1, 'Customer Portal Redesign', 1),
      (2, 'CI/CD Pipeline Upgrade',   3),
      (3, 'Spring Product Launch',    5),
      (4, 'Q3 Sales Dashboard',       7),
      (5, 'API Performance Audit',    1);
""")
conn.commit()

print("\n===All Employees w/ Dept. Name===")

cursor.execute("""
    SELECT e.name AS employees_name, d.name AS departments_name
    FROM employees AS e
    INNER JOIN departments AS d
    ON e.department_id = d.id""")
rows = cursor.fetchall()
for row in rows:
    print(f"   {row['employees_name']} - {row['departments_name']}")

print("\n===All Dept (even those w/ no employees)===")
cursor.execute("""
    SELECT e.name AS employees_name,  
    d.name AS departments_name
    FROM departments AS d
    LEFT JOIN employees AS e ON e.department_id = d.id""")

rows = cursor.fetchall()
for row in rows:
    print(f"   {row['employees_name']} - {row['departments_name']}")

print("\n===List all employees and the projects they lead + Emp w/ no lead===")
cursor.execute("""
    SELECT e.name AS employees_name, 
    p.title AS projects_title
    FROM employees AS e
    LEFT JOIN projects AS p ON p.employee_id = e.id""")
rows = cursor.fetchall()
for row in rows:
    print(f"   {row['employees_name']} - {row['projects_title']}")


print("\n===Find employees who don't lead any project (LEFT JOIN + IS NULL)===")
cursor.execute("""
    SELECT e.name AS employees_name 
    FROM employees AS e
    LEFT JOIN projects AS p ON p.employee_id = e.id
    WHERE p.id IS NULL""")
rows = cursor.fetchall()
for row in rows:
    print(f"   {row['employees_name']}")

print("\n===List all projects with the project lead's name AND their department name (requires joining 3 tables)===")
cursor.execute(""" 
    SELECT p.title AS projects_title,
    e.name AS employees_name,
    d.name AS departments_name
    FROM projects AS p
    INNER JOIN employees AS e ON p.employee_id = e.id
    INNER JOIN departments AS d ON e.department_id = d.id""")
rows = cursor.fetchall()
for row in rows:
    print(f"   {row['projects_title']} | {row['employees_name']} | {row['departments_name']}")





