
import sqlite3

DB_NAME = "student.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            email TEXT,
            cgpa REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_student(student_id, name, department, email, cgpa):
    conn = get_connection()

    try:
        conn.execute("""
            INSERT INTO students
            (student_id, name, department, email, cgpa)
            VALUES (?, ?, ?, ?, ?)
        """, (student_id, name, department, email, cgpa))

        conn.commit()
        return True, "Student added successfully!"

    except sqlite3.IntegrityError:
        return False, "Student ID already exists."

    finally:
        conn.close()


def get_all_students():
    conn = get_connection()

    cursor = conn.execute("""
        SELECT * FROM students
        ORDER BY student_id
    """)

    records = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return records


def get_student(student_id):
    conn = get_connection()

    cursor = conn.execute("""
        SELECT * FROM students
        WHERE student_id = ?
    """, (student_id,))

    record = cursor.fetchone()
    conn.close()

    return dict(record) if record else None


def update_student(student_id, name, department, email, cgpa):
    conn = get_connection()

    cursor = conn.execute("""
        UPDATE students
        SET name = ?, department = ?, email = ?, cgpa = ?
        WHERE student_id = ?
    """, (name, department, email, cgpa, student_id))

    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()

    return updated


def delete_student(student_id):
    conn = get_connection()

    cursor = conn.execute("""
        DELETE FROM students
        WHERE student_id = ?
    """, (student_id,))

    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()

    return deleted


def get_total_students():
    conn = get_connection()

    result = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    conn.close()
    return result

# ==========================================
# GET ALL STUDENT IDS FOR B-TREE INDEX
# ==========================================

def get_all_student_ids():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT student_id FROM students ORDER BY student_id"
    )

    rows = cursor.fetchall()

    conn.close()

    return [int(row[0]) for row in rows]
