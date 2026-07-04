from PySide6.QtWidgets import QFrame, QHBoxLayout, QVBoxLayout, QCheckBox, QLabel, QPushButton, QWidget, QGraphicsOpacityEffect
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QCursor
from datetime import datetime, date

class TaskCard(QFrame):
    status_changed = Signal(int, bool)
    edit_clicked = Signal(dict)
    delete_clicked = Signal(int)

    def __init__(self, task_data, parent=None):
        super().__init__(parent)
        self.task_data = task_data
        self.task_id = task_data['id']
        self.init_ui()

    def init_ui(self):
        completed = bool(self.task_data.get('completed', 0))
        self.setObjectName("TaskCardCompleted" if completed else "TaskCard")
        self.setProperty("class", "TaskCardCompleted" if completed else "TaskCard")
        
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(16, 12, 16, 12)
        main_layout.setSpacing(12)

        self.checkbox = QCheckBox()
        self.checkbox.setChecked(completed)
        self.checkbox.stateChanged.connect(self.on_checkbox_changed)
        self.checkbox.setCursor(Qt.PointingHandCursor)
        main_layout.addWidget(self.checkbox, 0, Qt.AlignVCenter)

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)

        title_row = QHBoxLayout()
        title_row.setSpacing(8)

        self.title_label = QLabel(self.task_data['title'])
        self.title_label.setObjectName("TaskTitleCompleted" if completed else "TaskTitle")
        self.title_label.setWordWrap(True)
        title_row.addWidget(self.title_label, 1)

        self.badges_widget = QWidget()
        badges_layout = QHBoxLayout(self.badges_widget)
        badges_layout.setContentsMargins(0, 0, 0, 0)
        badges_layout.setSpacing(6)

        category = self.task_data.get('category', 'インボックス')
        if category and category != 'インボックス':
            cat_badge = QLabel(category)
            cat_badge.setProperty("class", "Badge CategoryBadge")
            cat_badge.setAlignment(Qt.AlignCenter)
            badges_layout.addWidget(cat_badge)

        priority = self.task_data.get('priority', '中')
        pri_badge = QLabel(priority)
        pri_badge.setProperty("class", f"Badge Priority{priority}")
        pri_badge.setAlignment(Qt.AlignCenter)
        badges_layout.addWidget(pri_badge)

        due_date_str = self.task_data.get('due_date')
        if due_date_str:
            due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date()
            today = date.today()
            
            due_badge = QLabel(due_date.strftime("%Y年%m月%d日"))
            if due_date < today and not completed:
                due_badge.setProperty("class", "Badge DueDateBadge DueDateOverdue")
                due_badge.setText(f"期限切れ: {due_badge.text()}")
            elif due_date == today and not completed:
                due_badge.setProperty("class", "Badge DueDateBadge DueDateOverdue")
                due_badge.setText("今日")
            else:
                due_badge.setProperty("class", "Badge DueDateBadge")
                
            due_badge.setAlignment(Qt.AlignCenter)
            badges_layout.addWidget(due_badge)

        title_row.addWidget(self.badges_widget, 0, Qt.AlignVCenter)
        text_layout.addLayout(title_row)

        desc = self.task_data.get('description', '')
        self.desc_label = QLabel(desc)
        self.desc_label.setObjectName("TaskDescCompleted" if completed else "TaskDesc")
        self.desc_label.setWordWrap(True)
        if not desc:
            self.desc_label.hide()
        text_layout.addWidget(self.desc_label)

        main_layout.addLayout(text_layout, 1)

        self.btn_container = QWidget()
        btn_layout = QHBoxLayout(self.btn_container)
        btn_layout.setContentsMargins(0, 0, 0, 0)
        btn_layout.setSpacing(4)

        self.edit_btn = QPushButton()
        self.edit_btn.setProperty("class", "IconButton")
        self.edit_btn.setToolTip("タスクを編集")
        self.edit_btn.setCursor(Qt.PointingHandCursor)
        self.edit_btn.setText("✏️")
        self.edit_btn.clicked.connect(self.on_edit_clicked)
        btn_layout.addWidget(self.edit_btn)

        self.delete_btn = QPushButton()
        self.delete_btn.setProperty("class", "IconButton")
        self.delete_btn.setToolTip("タスクを削除")
        self.delete_btn.setCursor(Qt.PointingHandCursor)
        self.delete_btn.setText("🗑️")
        self.delete_btn.clicked.connect(self.on_delete_clicked)
        btn_layout.addWidget(self.delete_btn)

        main_layout.addWidget(self.btn_container, 0, Qt.AlignVCenter)
        self.btn_container.hide()

        if completed:
            self.opacity_effect = QGraphicsOpacityEffect(self)
            self.opacity_effect.setOpacity(0.6)
            self.setGraphicsEffect(self.opacity_effect)

    def enterEvent(self, event):
        self.btn_container.show()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.btn_container.hide()
        super().leaveEvent(event)

    def on_checkbox_changed(self, state):
        completed = (Qt.CheckState(state) == Qt.Checked)
        self.setObjectName("TaskCardCompleted" if completed else "TaskCard")
        self.title_label.setObjectName("TaskTitleCompleted" if completed else "TaskTitle")
        self.desc_label.setObjectName("TaskDescCompleted" if completed else "TaskDesc")
        
        if completed:
            opacity_effect = QGraphicsOpacityEffect(self)
            opacity_effect.setOpacity(0.6)
            self.setGraphicsEffect(opacity_effect)
        else:
            self.setGraphicsEffect(None)
            
        self.style().unpolish(self)
        self.style().polish(self)
        self.title_label.style().unpolish(self.title_label)
        self.title_label.style().polish(self.title_label)
        self.desc_label.style().unpolish(self.desc_label)
        self.desc_label.style().polish(self.desc_label)
        
        self.status_changed.emit(self.task_id, completed)

    def on_edit_clicked(self):
        self.edit_clicked.emit(self.task_data)

    def on_delete_clicked(self):
        self.delete_clicked.emit(self.task_id)
