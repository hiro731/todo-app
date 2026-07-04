import sqlite3
import os
from datetime import datetime

class Database:
    def __init__(self, db_path=None):
        if db_path is None:
            db_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "todo.db")
        
        self.db_path = db_path
        self._init_db()

    def _get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self):
        with self._get_connection() as conn:
            conn.execute("""
                 CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    category TEXT,
                    priority TEXT DEFAULT '中',
                    due_date TEXT,
                    completed INTEGER DEFAULT 0,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)
            conn.commit()

    def add_task(self, title, description="", category="インボックス", priority="中", due_date=None):
        now = datetime.now().isoformat()
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO tasks (title, description, category, priority, due_date, completed, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, 0, ?, ?)
                """,
                (title, description, category, priority, due_date, now, now)
            )
            conn.commit()
            return cursor.lastrowid

    def get_tasks(self, category_filter=None, status_filter=None, search_query=None, sort_by="due_date"):
        query = "SELECT * FROM tasks WHERE 1=1"
        params = []

        if category_filter:
            query += " AND category = ?"
            params.append(category_filter)

        if status_filter == 'completed':
            query += " AND completed = 1"
        elif status_filter == 'active':
            query += " AND completed = 0"

        if search_query:
            query += " AND (title LIKE ? OR description LIKE ?)"
            params.append(f"%{search_query}%")
            params.append(f"%{search_query}%")

        if sort_by == "priority":
            query += " ORDER BY CASE priority WHEN '高' THEN 1 WHEN '中' THEN 2 WHEN '低' THEN 3 ELSE 4 END ASC, created_at DESC"
        elif sort_by == "due_date":
            query += " ORDER BY CASE WHEN due_date IS NULL THEN 1 ELSE 0 END, due_date ASC, created_at DESC"
        elif sort_by == "title":
            query += " ORDER BY title COLLATE NOCASE ASC"
        else:
            query += " ORDER BY created_at DESC"

        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            return [dict(row) for row in cursor.fetchall()]

    def get_categories(self):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT category FROM tasks WHERE category IS NOT NULL AND category != ''")
            categories = [row[0] for row in cursor.fetchall()]
            if 'インボックス' not in categories:
                categories.insert(0, 'インボックス')
            return categories

    def update_task(self, task_id, title=None, description=None, category=None, priority=None, due_date=None, completed=None):
        updates = []
        params = []
        
        if title is not None:
            updates.append("title = ?")
            params.append(title)
        if description is not None:
            updates.append("description = ?")
            params.append(description)
        if category is not None:
            updates.append("category = ?")
            params.append(category)
        if priority is not None:
            updates.append("priority = ?")
            params.append(priority)
        if due_date is not None:
            updates.append("due_date = ?")
            params.append(due_date if due_date != "" else None)
        if completed is not None:
            updates.append("completed = ?")
            params.append(1 if completed else 0)

        if not updates:
            return False

        updates.append("updated_at = ?")
        params.append(datetime.now().isoformat())
        
        params.append(task_id)
        query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
        
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            return cursor.rowcount > 0

    def delete_task(self, task_id):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            conn.commit()
            return cursor.rowcount > 0
