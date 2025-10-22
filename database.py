import sqlite3

class DatabaseManager:
    def __init__(self, db_name="students.db"):
        self.db_name = db_name

    def connect(self):
        return sqlite3.connect(self.db_name)

    def create_table(self):
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    pib TEXT NOT NULL,
                    group_number TEXT,
                    birth_date TEXT,
                    average REAL,
                    desired_average REAL
                )
            """)
            conn.commit()

    def insert_student(self, pib, group_number, birth_date, average, desired_average):
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO students (pib, group_number, birth_date, average, desired_average)
                VALUES (?, ?, ?, ?, ?)
            """, (pib, group_number, birth_date, average, desired_average))
            conn.commit()

    def update_student(self, student_id, new_avg):
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute("""
                UPDATE students SET average = ? WHERE id = ?
            """, (new_avg, student_id))
            conn.commit()

    def delete_student(self, student_id):
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute("DELETE FROM students WHERE id = ?", (student_id,))
            conn.commit()