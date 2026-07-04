import unittest
import os
import tempfile
from todo.database import Database

class TestDatabase(unittest.TestCase):
    def setUp(self):
        self.db_fd, self.db_path = tempfile.mkstemp()
        self.db = Database(self.db_path)

    def tearDown(self):
        os.close(self.db_fd)
        os.unlink(self.db_path)

    def test_add_and_get_tasks(self):
        task_id = self.db.add_task(
            title="Test Task",
            description="Test Description",
            category="Work",
            priority="High",
            due_date="2026-07-04"
        )
        self.assertIsNotNone(task_id)

        tasks = self.db.get_tasks()
        self.assertEqual(len(tasks), 1)
        task = tasks[0]
        self.assertEqual(task['title'], "Test Task")

    def test_update_task(self):
        task_id = self.db.add_task(title="Original Title")
        success = self.db.update_task(task_id, completed=True)
        self.assertTrue(success)
        
        tasks = self.db.get_tasks()
        self.assertEqual(tasks[0]['completed'], 1)

    def test_delete_task(self):
        task_id = self.db.add_task(title="To Be Deleted")
        success = self.db.delete_task(task_id)
        self.assertTrue(success)

        tasks = self.db.get_tasks()
        self.assertEqual(len(tasks), 0)

if __name__ == "__main__":
    unittest.main()
