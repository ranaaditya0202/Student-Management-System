import sqlite3

def create_database():

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()

    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS students (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       name TEXT,
                       age INTEGER,
                       marks REAL
                    )
                    """)

    connection.commit()

    connection.close()

def insert_student(name, age, marks):

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO students(name, age, marks)
        VALUES (?, ?, ?)
        """,(name, age, marks))

    connection.commit()

    connection.close()

def fetch_students():

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()

    cursor.execute(
    "SELECT * FROM students"
    )

    students = cursor.fetchall()

    connection.close()

    return students

def search_student_db(student_id):

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()


    cursor.execute(
        """
        SELECT * FROM students
        WHERE id = ?
        """,
        (student_id,)
    )

    student = cursor.fetchone()

    connection.close()

    return student

def update_student_marks(student_id, new_marks):

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE students
        SET marks = ?
        WHERE id = ?
        """,
        (new_marks, student_id)
    )

    connection.commit()

    updated = cursor.rowcount

    connection.close()

    return updated

def delete_student_db(student_id):

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM students
        WHERE id = ?
        """,
        (student_id,)
    )

    connection.commit()

    deleted = cursor.rowcount

    connection.close()

    return deleted

def get_topper():

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM students
        ORDER BY marks DESC
        LIMIT 1
        """
    )

    topper = cursor.fetchone()

    connection.close()

    return topper

def student_report():

    connection = sqlite3.connect("student.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*), AVG(marks), MAX(marks), MIN(marks) FROM students"
    )

    report = cursor.fetchone()

    connection.close()

    return report