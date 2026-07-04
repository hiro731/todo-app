import sys
import os
import unittest
from unittest.mock import patch
from PySide6.QtWidgets import QApplication, QMessageBox
from PySide6.QtCore import Qt, QDate

# Set working directory to project root so imports work
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from todo.main_window import MainWindow
from todo.database import Database

# Create QApplication instance for test
app = QApplication.instance()
if not app:
    app = QApplication(sys.argv)

class TestToDoGUI(unittest.TestCase):
    def setUp(self):
        # Use a temporary database for isolation
        self.db_path = "todo_test.db"
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
            
        # Patch the Database instantiation inside MainWindow to use our test DB
        self.db_patcher = patch('todo.main_window.Database', return_value=Database(self.db_path))
        self.mock_db = self.db_patcher.start()
        
        self.window = MainWindow()

    def tearDown(self):
        self.db_patcher.stop()
        self.window.close()
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_gui_add_complete_edit_delete_flow(self):
        # 1. Simulate opening input panel and typing Japanese
        self.window.on_add_task_clicked()
        self.window.input_panel.title_input.setText("牛乳を買う")
        self.window.input_panel.desc_input.setPlainText("低脂肪乳 2本")
        self.window.input_panel.category_input.setText("買い物")
        self.window.input_panel.priority_input.setCurrentText("中")
        self.window.input_panel.due_date_enable.setChecked(True)
        self.window.input_panel.date_input.setDate(QDate(2026, 7, 10))
        
        # Submit the task
        self.window.input_panel.submit_task()
        app.processEvents()
        
        # Verify in DB
        db = self.window.db
        tasks = db.get_tasks()
        self.assertEqual(len(tasks), 1)
        task = tasks[0]
        self.assertEqual(task['title'], "牛乳を買う")
        self.assertEqual(task['description'], "低脂肪乳 2本")
        self.assertEqual(task['category'], "買い物")
        self.assertEqual(task['priority'], "中")
        self.assertEqual(task['due_date'], "2026-07-10")
        self.assertEqual(task['completed'], 0)
        
        # 2. Verify UI TaskCard is created and matches
        cards = []
        for i in range(self.window.cards_layout.count() - 1):
            widget = self.window.cards_layout.itemAt(i).widget()
            if widget:
                cards.append(widget)
        
        self.assertEqual(len(cards), 1)
        card = cards[0]
        self.assertEqual(card.title_label.text(), "牛乳を買う")
        self.assertEqual(card.desc_label.text(), "低脂肪乳 2本")
        
        # 3. Simulate Toggle Completion (Space/Checkbox click)
        card.checkbox.setChecked(True) # This triggers status_changed -> db update
        app.processEvents()
        
        # Verify in DB
        tasks = db.get_tasks()
        self.assertEqual(tasks[0]['completed'], 1)
        
        # 4. Simulate Edit (changing title and priority)
        card.on_edit_clicked()
        app.processEvents()
        self.assertEqual(self.window.input_panel.editing_task_id, task['id'])
        
        self.window.input_panel.title_input.setText("牛乳と卵を買う")
        self.window.input_panel.priority_input.setCurrentText("高")
        self.window.input_panel.submit_task()
        app.processEvents()
        
        # Verify in DB
        tasks = db.get_tasks()
        self.assertEqual(tasks[0]['title'], "牛乳と卵を買う")
        self.assertEqual(tasks[0]['priority'], "高")
        
        # 5. Simulate Delete
        # Mock QMessageBox.question to return Yes
        with patch('PySide6.QtWidgets.QMessageBox.question', return_value=QMessageBox.Yes):
            new_cards = []
            for i in range(self.window.cards_layout.count() - 1):
                widget = self.window.cards_layout.itemAt(i).widget()
                if widget:
                    new_cards.append(widget)
            self.assertEqual(len(new_cards), 1)
            new_cards[0].on_delete_clicked()
            app.processEvents()
            
        # Verify deleted in DB
        tasks = db.get_tasks()
        self.assertEqual(len(tasks), 0)

if __name__ == '__main__':
    unittest.main()
