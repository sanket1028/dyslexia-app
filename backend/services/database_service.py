import sqlite3
from datetime import datetime

class DatabaseService:
    def __init__(self, db_path="user_progress.db"):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS user_progress (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    difficulty TEXT NOT NULL,
                    word TEXT NOT NULL,
                    correct BOOLEAN NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()

    def log_attempt(self, difficulty, word, correct):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO user_progress (difficulty, word, correct) VALUES (?, ?, ?)',
                (difficulty, word, correct)
            )
            conn.commit()

    def get_user_level(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT difficulty, COUNT(*) as count, 
                SUM(CASE WHEN correct = 1 THEN 1 ELSE 0 END) as correct_count
                FROM user_progress
                GROUP BY difficulty
                ORDER BY timestamp DESC
                LIMIT 10
            ''')
            results = cursor.fetchall()
            
            if not results:
                return "medium"  # default level
                
            success_rate = sum(r[2] for r in results) / sum(r[1] for r in results)
            
            if success_rate > 0.8:
                return "hard"
            elif success_rate < 0.4:
                return "easy"
            return "medium"
