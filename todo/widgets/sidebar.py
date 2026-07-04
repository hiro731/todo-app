from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QFrame, QProgressBar, QScrollArea)
from PySide6.QtCore import Qt, Signal

class Sidebar(QWidget):
    filter_changed = Signal(str, str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.category_buttons = []
        self.active_filter_btn = None
        self.init_ui()

    def init_ui(self):
        self.setObjectName("SidebarFrame")
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 20, 10, 20)
        layout.setSpacing(15)

        app_title = QLabel("🎯 Antigravity ToDo")
        app_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #cba6f7; padding: 0 10px 10px 10px;")
        layout.addWidget(app_title)

        lbl_filters = QLabel("フィルター")
        lbl_filters.setStyleSheet("font-size: 11px; font-weight: bold; color: #585b70; padding-left: 10px;")
        layout.addWidget(lbl_filters)

        filters_layout = QVBoxLayout()
        filters_layout.setSpacing(4)
        filters_layout.setContentsMargins(0, 0, 0, 0)

        self.btn_all = self.create_nav_btn("📥 すべてのタスク", "all")
        self.btn_today = self.create_nav_btn("📅 今日", "today")
        self.btn_upcoming = self.create_nav_btn("📆 今後", "upcoming")
        self.btn_overdue = self.create_nav_btn("⚠️ 期限切れ", "overdue")
        self.btn_completed = self.create_nav_btn("✅ 完了済み", "completed")

        self.btn_all.setChecked(True)
        self.active_filter_btn = self.btn_all

        filters_layout.addWidget(self.btn_all)
        filters_layout.addWidget(self.btn_today)
        filters_layout.addWidget(self.btn_upcoming)
        filters_layout.addWidget(self.btn_overdue)
        filters_layout.addWidget(self.btn_completed)
        layout.addLayout(filters_layout)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        line.setStyleSheet("background-color: #313244; max-height: 1px; border: none;")
        layout.addWidget(line)

        lbl_categories = QLabel("カテゴリ")
        lbl_categories.setStyleSheet("font-size: 11px; font-weight: bold; color: #585b70; padding-left: 10px;")
        layout.addWidget(lbl_categories)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background-color: transparent;")
        
        self.cats_container = QWidget()
        self.cats_container.setStyleSheet("background-color: transparent;")
        self.cats_layout = QVBoxLayout(self.cats_container)
        self.cats_layout.setContentsMargins(0, 0, 0, 0)
        self.cats_layout.setSpacing(4)
        self.cats_layout.addStretch()
        
        scroll.setWidget(self.cats_container)
        layout.addWidget(scroll, 1)

        line2 = QFrame()
        line2.setFrameShape(QFrame.HLine)
        line2.setFrameShadow(QFrame.Sunken)
        line2.setStyleSheet("background-color: #313244; max-height: 1px; border: none;")
        layout.addWidget(line2)

        stats_widget = QWidget()
        stats_layout = QVBoxLayout(stats_widget)
        stats_layout.setContentsMargins(10, 5, 10, 5)
        stats_layout.setSpacing(6)

        stats_header = QLabel("あなたの進捗")
        stats_header.setStyleSheet("font-size: 11px; font-weight: bold; color: #585b70;")
        stats_layout.addWidget(stats_header)

        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        self.progress_bar.setFixedHeight(18)
        stats_layout.addWidget(self.progress_bar)

        self.stats_text = QLabel("0 of 0 tasks completed")
        self.stats_text.setStyleSheet("font-size: 11px; color: #a6adc8;")
        stats_layout.addWidget(self.stats_text)

        layout.addWidget(stats_widget)

    def create_nav_btn(self, text, filter_type, category_value=None):
        btn = QPushButton(text)
        btn.setProperty("class", "SidebarBtn")
        btn.setCheckable(True)
        btn.setAutoExclusive(True)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFixedHeight(36)
        
        btn.clicked.connect(lambda: self.on_nav_btn_clicked(btn, filter_type, category_value))
        return btn

    def on_nav_btn_clicked(self, clicked_btn, filter_type, category_value):
        self.active_filter_btn = clicked_btn
        self.filter_changed.emit(filter_type, category_value or "")

    def update_categories(self, categories):
        for btn in self.category_buttons:
            self.cats_layout.removeWidget(btn)
            btn.deleteLater()
        self.category_buttons.clear()
        
        for i, cat in enumerate(categories):
            btn = self.create_nav_btn(f"🏷️ {cat}", "category", cat)
            self.cats_layout.insertWidget(i, btn)
            self.category_buttons.append(btn)
            
            if self.active_filter_btn and self.active_filter_btn.text() == f"🏷️ {cat}":
                btn.setChecked(True)
                self.active_filter_btn = btn

    def update_progress(self, completed_count, total_count):
        if total_count == 0:
            percentage = 0
        else:
            percentage = int((completed_count / total_count) * 100)
            
        self.progress_bar.setValue(percentage)
        self.stats_text.setText(f"{total_count}件中 {completed_count}件のタスクが完了")
