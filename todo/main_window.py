import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QHBoxLayout, 
                             QVBoxLayout, QScrollArea, QFrame, QLineEdit, 
                             QComboBox, QPushButton, QLabel, QSplitter,
                             QSystemTrayIcon, QMenu, QMessageBox)
from PySide6.QtCore import Qt, Signal, Slot
from PySide6.QtGui import QIcon, QPixmap, QPainter, QColor, QAction
from datetime import date

import os
# Allow executing this script directly from command line
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import modules from our package
from todo.database import Database
from todo.styles import DARK_STYLE
from todo.widgets.sidebar import Sidebar
from todo.widgets.task_card import TaskCard
from todo.widgets.input_panel import TaskInputPanel

def create_app_icon():
    """Generates a high-quality circular app icon dynamically using QPainter"""
    pixmap = QPixmap(64, 64)
    pixmap.fill(Qt.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.Antialiasing)
    
    # Draw circular outer border (Lavender)
    painter.setBrush(QColor("#cba6f7"))
    painter.setPen(Qt.NoPen)
    painter.drawEllipse(4, 4, 56, 56)
    
    # Draw inner circle (Dark crust)
    painter.setBrush(QColor("#11111b"))
    painter.drawEllipse(10, 10, 44, 44)
    
    # Draw green accent dot (Complete checkmark aesthetic)
    painter.setBrush(QColor("#a6e3a1"))
    painter.drawEllipse(24, 24, 16, 16)
    
    painter.end()
    return QIcon(pixmap)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.current_filter_type = 'all'
        self.current_filter_value = ''
        self.current_sort = 'due_date'
        self.search_text = ''
        
        self.init_ui()
        self.init_tray()
        
        # Load data
        self.load_categories()
        self.load_tasks()
        
        # Check and notify for due tasks after UI loads
        self.check_due_tasks()

    def init_ui(self):
        self.setWindowTitle("Antigravity ToDo")
        self.resize(950, 650)
        self.setMinimumSize(800, 500)
        
        # Set app icon
        app_icon = create_app_icon()
        self.setWindowIcon(app_icon)
        
        # Apply main dark QSS styling
        self.setStyleSheet(DARK_STYLE)

        # Main splitter (separating Sidebar from main workspace)
        main_splitter = QSplitter(Qt.Horizontal)
        main_splitter.setHandleWidth(1)
        main_splitter.setStyleSheet("QSplitter::handle { background-color: #313244; }")
        
        # 1. Sidebar (Left Pane)
        self.sidebar = Sidebar()
        self.sidebar.filter_changed.connect(self.on_filter_changed)
        main_splitter.addWidget(self.sidebar)

        # 2. Main Content & Edit Panel Workspace (Middle/Right)
        workspace_layout = QHBoxLayout()
        workspace_layout.setContentsMargins(0, 0, 0, 0)
        workspace_layout.setSpacing(0)
        
        # Task List Panel (Middle)
        task_list_container = QFrame()
        task_list_container.setObjectName("TaskListFrame")
        task_list_layout = QVBoxLayout(task_list_container)
        task_list_layout.setContentsMargins(0, 0, 0, 0)
        task_list_layout.setSpacing(0)

        # Task List Header (Search, Sort, Tray, Add)
        header_frame = QFrame()
        header_frame.setObjectName("HeaderFrame")
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(20, 16, 20, 16)
        header_layout.setSpacing(12)

        # Search Bar
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("🔍 タスクを検索...")
        self.search_bar.textChanged.connect(self.on_search_changed)
        header_layout.addWidget(self.search_bar, 1)

        # Sort Dropdown
        self.sort_combo = QComboBox()
        self.sort_combo.addItem("📅 期限で並べ替え", "due_date")
        self.sort_combo.addItem("🔥 優先度で並べ替え", "priority")
        self.sort_combo.addItem("🔤 名前で並べ替え", "title")
        self.sort_combo.currentIndexChanged.connect(self.on_sort_changed)
        header_layout.addWidget(self.sort_combo)

        # Minimize to Tray Button (explicit action)
        self.minimize_tray_btn = QPushButton("📥 トレイに最小化")
        self.minimize_tray_btn.setProperty("class", "SecondaryBtn")
        self.minimize_tray_btn.setCursor(Qt.PointingHandCursor)
        self.minimize_tray_btn.clicked.connect(self.on_minimize_to_tray)
        header_layout.addWidget(self.minimize_tray_btn)

        # Add Task Button
        self.add_task_btn = QPushButton("＋ タスクを追加")
        self.add_task_btn.setProperty("class", "PrimaryBtn")
        self.add_task_btn.setCursor(Qt.PointingHandCursor)
        self.add_task_btn.clicked.connect(self.on_add_task_clicked)
        header_layout.addWidget(self.add_task_btn)

        task_list_layout.addWidget(header_frame)

        # Scroll Area for Task Cards
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.NoFrame)
        self.scroll_area.setStyleSheet("background-color: transparent;")
        
        self.scroll_content = QWidget()
        self.scroll_content.setStyleSheet("background-color: transparent;")
        self.cards_layout = QVBoxLayout(self.scroll_content)
        self.cards_layout.setContentsMargins(20, 16, 20, 16)
        self.cards_layout.setSpacing(10)
        self.cards_layout.addStretch()
        
        self.scroll_area.setWidget(self.scroll_content)
        task_list_layout.addWidget(self.scroll_area)
        
        # 3. Task Input Panel (Right Side Drawer)
        self.input_panel = TaskInputPanel()
        self.input_panel.setObjectName("InputPanel")
        self.input_panel.task_submitted.connect(self.on_task_submitted)

        self.input_panel.cancelled.connect(self.on_input_panel_cancelled)
        
        workspace_splitter = QSplitter(Qt.Horizontal)
        workspace_splitter.setHandleWidth(1)
        workspace_splitter.setStyleSheet("QSplitter::handle { background-color: #313244; }")
        
        workspace_splitter.addWidget(task_list_container)
        workspace_splitter.addWidget(self.input_panel)
        
        self.input_panel.hide()
        main_splitter.addWidget(workspace_splitter)
        
        main_splitter.setStretchFactor(0, 1)
        main_splitter.setStretchFactor(1, 4)
        
        self.setCentralWidget(main_splitter)

    def init_tray(self):
        """Initializes the System Tray Icon and its Menu"""
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(self.windowIcon())
        
        tray_menu = QMenu(self)
        
        show_action = QAction("アプリを表示", self)
        show_action.triggered.connect(self.show_normal)
        tray_menu.addAction(show_action)
        
        minimize_action = QAction("トレイに最小化", self)
        minimize_action.triggered.connect(self.on_minimize_to_tray)
        tray_menu.addAction(minimize_action)
        
        tray_menu.addSeparator()
        
        quit_action = QAction("終了", self)
        quit_action.triggered.connect(QApplication.instance().quit)
        tray_menu.addAction(quit_action)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()
        
        # Tray icon double-click or trigger restores window
        self.tray_icon.activated.connect(self.on_tray_icon_activated)

    def on_tray_icon_activated(self, reason):
        if reason in (QSystemTrayIcon.Trigger, QSystemTrayIcon.DoubleClick):
            if self.isVisible():
                self.hide()
            else:
                self.show_normal()

    def show_normal(self):
        self.showNormal()
        self.activateWindow()

    def on_minimize_to_tray(self):
        self.hide()
        if self.tray_icon.isVisible():
            self.tray_icon.showMessage(
                "Antigravity ToDo",
                "システムトレイに最小化しました。トレイアイコンをダブルクリックして再表示できます。",
                QSystemTrayIcon.Information,
                2000
            )

    def check_due_tasks(self):
        """Notifies the user about today's tasks and overdue tasks on app launch"""
        tasks = self.db.get_tasks(status_filter='active')
        today_str = date.today().isoformat()
        
        overdue_count = 0
        today_count = 0
        
        for task in tasks:
            due_date_str = task['due_date']
            if due_date_str:
                if due_date_str < today_str:
                    overdue_count += 1
                elif due_date_str == today_str:
                    today_count += 1
                    
        if overdue_count > 0 or today_count > 0:
            msg_parts = []
            if today_count > 0:
                msg_parts.append(f"本日期限のタスク: {today_count}件")
            if overdue_count > 0:
                msg_parts.append(f"期限切れのタスク: {overdue_count}件")
                
            self.tray_icon.showMessage(
                "保留中のタスク",
                " • " + "\n • ".join(msg_parts),
                QSystemTrayIcon.Warning if overdue_count > 0 else QSystemTrayIcon.Information,
                6000
            )

    def load_categories(self):
        categories = self.db.get_categories()
        self.sidebar.update_categories(categories)
        self.input_panel.update_categories_list(categories)

    def load_tasks(self):
        while self.cards_layout.count() > 1:
            item = self.cards_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        all_tasks = self.db.get_tasks(sort_by=self.current_sort)
        
        today_str = date.today().isoformat()
        filtered_tasks = []
        
        completed_tasks_count = 0
        total_tasks_count = len(all_tasks)
        
        for task in all_tasks:
            completed = bool(task['completed'])
            if completed:
                completed_tasks_count += 1
                
            due_date = task['due_date']
            
            if self.search_text:
                q = self.search_text.lower()
                title_matches = q in task['title'].lower()
                desc_matches = q in (task['description'] or '').lower()
                if not (title_matches or desc_matches):
                    continue
            
            if self.current_filter_type == 'all':
                pass
            elif self.current_filter_type == 'completed':
                if not completed:
                    continue
            elif self.current_filter_type == 'today':
                if completed or due_date != today_str:
                    continue
            elif self.current_filter_type == 'upcoming':
                if completed or not due_date or due_date <= today_str:
                    continue
            elif self.current_filter_type == 'overdue':
                if completed or not due_date or due_date >= today_str:
                    continue
            elif self.current_filter_type == 'category':
                if task['category'] != self.current_filter_value:
                    continue
                    
            filtered_tasks.append(task)

        if not filtered_tasks:
            empty_lbl = QLabel("タスクが見つかりません。ゆっくりするか、タスクを追加しましょう！ ☕")
            empty_lbl.setAlignment(Qt.AlignCenter)
            empty_lbl.setStyleSheet("color: #585b70; font-size: 14px; margin-top: 50px;")
            self.cards_layout.insertWidget(0, empty_lbl)
        else:
            for task in filtered_tasks:
                card = TaskCard(task)
                card.status_changed.connect(self.on_task_status_changed)
                card.edit_clicked.connect(self.on_task_edit_clicked)
                card.delete_clicked.connect(self.on_task_delete_clicked)
                self.cards_layout.insertWidget(self.cards_layout.count() - 1, card)

        self.sidebar.update_progress(completed_tasks_count, total_tasks_count)

    # Slots
    @Slot(str, str)
    def on_filter_changed(self, filter_type, filter_value):
        self.current_filter_type = filter_type
        self.current_filter_value = filter_value
        self.load_tasks()

    @Slot(str)
    def on_search_changed(self, text):
        self.search_text = text.strip()
        self.load_tasks()

    @Slot(int)
    def on_sort_changed(self, index):
        self.current_sort = self.sort_combo.itemData(index)
        self.load_tasks()

    @Slot()
    def on_add_task_clicked(self):
        self.input_panel.clear_fields()
        self.load_categories()
        self.input_panel.show()
        self.input_panel.title_input.setFocus()

    @Slot(dict)
    def on_task_submitted(self, task_data):
        if 'id' in task_data:
            self.db.update_task(
                task_data['id'],
                title=task_data['title'],
                description=task_data['description'],
                category=task_data['category'],
                priority=task_data['priority'],
                due_date=task_data['due_date']
            )
        else:
            self.db.add_task(
                title=task_data['title'],
                description=task_data['description'],
                category=task_data['category'],
                priority=task_data['priority'],
                due_date=task_data['due_date']
            )
            
        self.input_panel.hide()
        self.load_categories()
        self.load_tasks()

    @Slot()
    def on_input_panel_cancelled(self):
        self.input_panel.hide()

    @Slot(int, bool)
    def on_task_status_changed(self, task_id, completed):
        self.db.update_task(task_id, completed=completed)
        self.load_tasks()

    @Slot(dict)
    def on_task_edit_clicked(self, task_data):
        self.input_panel.set_task(task_data)
        self.input_panel.show()

    @Slot(int)
    def on_task_delete_clicked(self, task_id):
        reply = QMessageBox.question(
            self, 'タスクの削除', 'このタスクを削除してもよろしいですか？',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.db.delete_task(task_id)
            self.load_categories()
            self.load_tasks()

    def closeEvent(self, event):
        """Close button (X) completely quits the application now"""
        event.accept()

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Antigravity ToDo")
    
    if not QSystemTrayIcon.isSystemTrayAvailable():
        print("Warning: System tray is not available on this system.")
        
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
