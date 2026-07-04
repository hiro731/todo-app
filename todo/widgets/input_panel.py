from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, 
                             QLineEdit, QTextEdit, QComboBox, QDateEdit, 
                             QCheckBox, QPushButton, QLabel, QCompleter)
from PySide6.QtCore import Qt, Signal, QDate, QStringListModel
from PySide6.QtGui import QPalette, QColor
from datetime import datetime

class TaskInputPanel(QWidget):
    task_submitted = Signal(dict)
    cancelled = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.editing_task_id = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        self.panel_title = QLabel("新規タスク追加")
        self.panel_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #cba6f7;")
        layout.addWidget(self.panel_title)

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("何をする必要がありますか？（例：宿題を終わらせる）")
        self.title_input.returnPressed.connect(self.submit_task)
        layout.addWidget(self.title_input)

        self.desc_input = QTextEdit()
        self.desc_input.setPlaceholderText("説明を追加...（任意）")
        self.desc_input.setMaximumHeight(80)
        layout.addWidget(self.desc_input)

        grid = QGridLayout()
        grid.setSpacing(10)

        grid.addWidget(QLabel("カテゴリ:"), 0, 0)
        
        cat_container = QVBoxLayout()
        cat_container.setSpacing(4)
        
        self.category_input = QLineEdit()
        self.category_input.setPlaceholderText("例：プライベート、仕事")
        cat_container.addWidget(self.category_input)
        
        self.tags_widget = QWidget()
        self.tags_layout = QHBoxLayout(self.tags_widget)
        self.tags_layout.setContentsMargins(0, 0, 0, 0)
        self.tags_layout.setSpacing(6)
        cat_container.addWidget(self.tags_widget)
        
        grid.addLayout(cat_container, 0, 1)

        # Apply high contrast placeholder text colors explicitly
        for widget in [self.title_input, self.desc_input, self.category_input]:
            palette = widget.palette()
            palette.setColor(QPalette.PlaceholderText, QColor("#a6adc8")) # High-contrast gray
            widget.setPalette(palette)

        grid.addWidget(QLabel("優先度:"), 1, 0)
        self.priority_input = QComboBox()
        self.priority_input.addItems(["低", "中", "高"])
        self.priority_input.setCurrentText("中")
        grid.addWidget(self.priority_input, 1, 1)

        grid.addWidget(QLabel("期限:"), 2, 0)
        due_date_layout = QHBoxLayout()
        self.due_date_enable = QCheckBox()
        self.due_date_enable.stateChanged.connect(self.toggle_date_input)
        
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setEnabled(False)
        
        due_date_layout.addWidget(self.due_date_enable)
        due_date_layout.addWidget(self.date_input, 1)
        grid.addLayout(due_date_layout, 2, 1)

        layout.addLayout(grid)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(8)

        self.cancel_btn = QPushButton("キャンセル")
        self.cancel_btn.setProperty("class", "SecondaryBtn")
        self.cancel_btn.setCursor(Qt.PointingHandCursor)
        self.cancel_btn.clicked.connect(self.on_cancel)
        btn_layout.addWidget(self.cancel_btn)

        self.submit_btn = QPushButton("タスクを追加")
        self.submit_btn.setProperty("class", "PrimaryBtn")
        self.submit_btn.setCursor(Qt.PointingHandCursor)
        self.submit_btn.clicked.connect(self.submit_task)
        btn_layout.addWidget(self.submit_btn)

        layout.addLayout(btn_layout)

    def toggle_date_input(self, state):
        self.date_input.setEnabled(Qt.CheckState(state) == Qt.Checked)

    def update_categories_list(self, categories):
        current_text = self.category_input.text()
        
        # Clear existing tag buttons
        while self.tags_layout.count() > 0:
            item = self.tags_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
                
        unique_cats = list(set(["インボックス", "仕事", "プライベート", "買い物"] + categories))
        
        # Limit to 4 tags to fit the drawer layout neatly
        for cat in sorted(unique_cats)[:4]:
            btn = QPushButton(cat)
            btn.setProperty("class", "QuickTagBtn")
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked=False, name=cat: self.category_input.setText(name))
            self.tags_layout.addWidget(btn)
            
        self.tags_layout.addStretch()
        self.category_input.setText(current_text if current_text else "インボックス")

    def set_task(self, task_data):
        self.editing_task_id = task_data['id']
        self.panel_title.setText("タスクを編集")
        self.panel_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #f5c2e7;")
        self.submit_btn.setText("変更を保存")
        
        self.title_input.setText(task_data['title'])
        self.desc_input.setPlainText(task_data.get('description', '') or '')
        self.category_input.setText(task_data.get('category', 'インボックス') or 'インボックス')
        self.priority_input.setCurrentText(task_data.get('priority', '中') or '中')
        
        due_date_str = task_data.get('due_date')
        if due_date_str:
            self.due_date_enable.setChecked(True)
            self.date_input.setEnabled(True)
            qdate = QDate.fromString(due_date_str, "yyyy-MM-dd")
            if qdate.isValid():
                self.date_input.setDate(qdate)
        else:
            self.due_date_enable.setChecked(False)
            self.date_input.setEnabled(False)
            self.date_input.setDate(QDate.currentDate())
        
        self.title_input.setFocus()

    def clear_fields(self):
        self.editing_task_id = None
        self.panel_title.setText("新規タスク追加")
        self.panel_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #cba6f7;")
        self.submit_btn.setText("タスクを追加")
        
        self.title_input.clear()
        self.desc_input.clear()
        self.category_input.setText("インボックス")
        self.priority_input.setCurrentText("中")
        self.due_date_enable.setChecked(False)
        self.date_input.setEnabled(False)
        self.date_input.setDate(QDate.currentDate())

    def submit_task(self):
        title = self.title_input.text().strip()
        if not title:
            self.title_input.setStyleSheet("border: 1px solid #f38ba8;")
            return
        
        self.title_input.setStyleSheet("")
        
        description = self.desc_input.toPlainText().strip()
        category = self.category_input.text().strip() or "インボックス"
        priority = self.priority_input.currentText()
        
        due_date = None
        if self.due_date_enable.isChecked():
            due_date = self.date_input.date().toString("yyyy-MM-dd")
            
        task_data = {
            'title': title,
            'description': description,
            'category': category,
            'priority': priority,
            'due_date': due_date
        }
        
        if self.editing_task_id is not None:
            task_data['id'] = self.editing_task_id
            
        self.task_submitted.emit(task_data)
        self.clear_fields()

    def on_cancel(self):
        self.clear_fields()
        self.cancelled.emit()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.on_cancel()
        else:
            super().keyPressEvent(event)
