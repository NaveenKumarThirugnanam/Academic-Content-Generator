# Handles all database operations
import sqlite3

class DatabaseManager:
    def __init__(self, db_path='academic_content.db'):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # ...existing code for table creation...
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS syllabi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                available_days INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS lesson_plans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                syllabus_id INTEGER,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (syllabus_id) REFERENCES syllabi (id)
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                syllabus_id INTEGER,
                difficulty_level TEXT,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (syllabus_id) REFERENCES syllabi (id)
            )
        ''')
        conn.commit()
        conn.close()

    def save_syllabus(self, title, content, available_days):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO syllabi (title, content, available_days) VALUES (?, ?, ?)', 
                      (title, content, available_days))
        syllabus_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return syllabus_id

    def save_lesson_plan(self, syllabus_id, content):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO lesson_plans (syllabus_id, content) VALUES (?, ?)', (syllabus_id, content))
        conn.commit()
        conn.close()

    def save_assessment(self, syllabus_id, difficulty_level, content):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO assessments (syllabus_id, difficulty_level, content) VALUES (?, ?, ?)', 
                      (syllabus_id, difficulty_level, content))
        conn.commit()
        conn.close()
