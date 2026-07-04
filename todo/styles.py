DARK_STYLE = """
/* Global Window Styling */
QMainWindow {
    background-color: #11111b; /* Crust */
    color: #cdd6f4;            /* Text */
    font-family: 'Segoe UI', 'SF Pro Text', 'Outfit', 'Inter', sans-serif;
    font-size: 13px;
}

/* ScrollBar Styling */
QScrollBar:vertical {
    border: none;
    background: #11111b;
    width: 8px;
    margin: 0px;
}
QScrollBar::handle:vertical {
    background: #45475a; /* Surface 1 */
    min-height: 20px;
    border-radius: 4px;
}
QScrollBar::handle:vertical:hover {
    background: #585b70; /* Surface 2 */
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

/* Sidebar styling */
#SidebarFrame {
    background-color: #1e1e2e; /* Base */
    border-right: 1px solid #313244;
    padding: 10px;
}

/* Task List Pane */
QFrame#TaskListFrame {
    background-color: #11111b; /* Crust */
}

/* Input Panel Drawer styling */
QWidget#InputPanel {
    background-color: #1e1e2e;
    border-left: 1px solid #313244;
}


/* Sidebar Navigation Items */
QPushButton[class~="SidebarBtn"] {
    background-color: transparent;
    color: #a6adc8; /* Subtext 0 */
    border: none;
    border-left: 3px solid transparent; /* Prevents layout shifting */
    border-radius: 6px;
    border-top-left-radius: 0px;
    border-bottom-left-radius: 0px;
    padding: 8px 12px;
    padding-left: 9px;
    text-align: left;
    font-weight: normal; /* Normal weight for unchecked items */
    font-size: 13px;
}
QPushButton[class~="SidebarBtn"]:hover {
    background-color: #313244; /* Surface 0 */
    color: #cdd6f4;
}
#SidebarFrame QPushButton[class~="SidebarBtn"]:checked,
#SidebarFrame QPushButton[class~="SidebarBtn"]:checked:hover,
#SidebarFrame QPushButton[class~="SidebarBtn"]:checked:pressed {
    background-color: rgba(203, 166, 247, 0.15); /* Beautiful translucent mauve background */
    color: #cba6f7; /* Vibrant mauve text */
    border-left: 3px solid #cba6f7; /* Vertical indicator line */
    font-weight: bold; /* Bold highlight for checked/selected item */
}




/* Standard Inputs & Fields */
QLineEdit, QTextEdit, QComboBox, QDateEdit {
    background-color: #11111b; /* Deeper dark background for higher contrast */
    color: #ffffff;            /* High-contrast white text */
    border: 1px solid #45475a;
    border-radius: 6px;
    padding: 8px 12px;
    selection-background-color: #cba6f7;
    selection-color: #11111b;
}
QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QDateEdit:focus {
    border: 1px solid #cba6f7; /* Mauve */
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 25px;
    border-left: none;
}
QComboBox:!editable {
    color: #ffffff;             /* Explicitly force white text for selected item display */
    background-color: #11111b;  /* Force dark background */
    padding-left: 12px;
}
QComboBox:!editable:hover {
    background-color: #313244;
}
QComboBox QAbstractItemView {
    background-color: #1e1e2e;
    color: #cdd6f4;
    selection-background-color: #cba6f7;
    selection-color: #11111b;
    border: 1px solid #313244;
    border-radius: 6px;
    padding: 4px;
}
QComboBox QAbstractItemView::item {
    padding: 6px 12px;
    color: #cdd6f4;
}
QComboBox QAbstractItemView::item:selected {
    background-color: #cba6f7;
    color: #11111b;
}


/* Buttons */
QPushButton[class~="PrimaryBtn"] {
    background-color: #cba6f7; /* Mauve */
    color: #11111b;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: bold;
}
QPushButton[class~="PrimaryBtn"]:hover {
    background-color: #f5c2e7; /* Pink */
}
QPushButton[class~="PrimaryBtn"]:pressed {
    background-color: #b4befe; /* Lavender */
}

QPushButton[class~="SecondaryBtn"] {
    background-color: #313244; /* Surface 0 */
    color: #cdd6f4;
    border: 1px solid #45475a;
    border-radius: 6px;
    padding: 8px 16px;
}
QPushButton[class~="SecondaryBtn"]:hover {
    background-color: #45475a;
    border-color: #585b70;
}

QPushButton[class~="DangerBtn"] {
    background-color: #f38ba8; /* Red */
    color: #11111b;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: bold;
}
QPushButton[class~="DangerBtn"]:hover {
    background-color: #eba0ac; /* Maroon */
}

QPushButton[class~="IconButton"] {
    background-color: transparent;
    border: none;
    border-radius: 4px;
    padding: 4px;
}
QPushButton[class~="IconButton"]:hover {
    background-color: #313244;
}

QPushButton[class~="QuickTagBtn"] {
    background-color: rgba(203, 166, 247, 0.1);
    color: #cba6f7;
    border: 1px solid rgba(203, 166, 247, 0.2);
    border-radius: 4px;
    padding: 2px 6px;
    font-size: 11px;
    font-weight: bold;
}
QPushButton[class~="QuickTagBtn"]:hover {
    background-color: rgba(203, 166, 247, 0.25);
    border-color: rgba(203, 166, 247, 0.5);
}


/* Custom CheckBox (Task Card completion check) */
QCheckBox {
    spacing: 8px;
}
QCheckBox::indicator {
    width: 20px;
    height: 20px;
    border: 2px solid #585b70;
    border-radius: 10px; /* Circular */
    background-color: transparent;
}
QCheckBox::indicator:unchecked:hover {
    border-color: #cba6f7;
}
QCheckBox::indicator:checked {
    border: 2px solid #a6e3a1; /* Green */
    background-color: #a6e3a1;
    image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='black' width='14px' height='14px'><path d='M0 0h24v24H0V0z' fill='none'/><path d='M9 16.2L4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4L9 16.2z'/></svg>");
}

/* Card Styling for individual tasks */
QFrame[class~="TaskCard"] {
    background-color: #1e1e2e;
    border: 1px solid #313244;
    border-radius: 8px;
    padding: 12px;
}
QFrame[class~="TaskCard"]:hover {
    border-color: #45475a;
    background-color: #252538;
}

QFrame[class~="TaskCardCompleted"] {
    background-color: #181825;
    border: 1px solid #313244;
    border-radius: 8px;
    padding: 12px;
}

/* Typography elements */
QLabel#TaskTitle {
    font-size: 15px;
    font-weight: bold;
    color: #cdd6f4;
}
QLabel#TaskTitleCompleted {
    font-size: 15px;
    font-weight: bold;
    color: #6c7086;
    text-decoration: line-through;
}

QLabel#TaskDesc {
    font-size: 12px;
    color: #a6adc8;
}
QLabel#TaskDescCompleted {
    font-size: 12px;
    color: #585b70;
    text-decoration: line-through;
}

/* Badges for Tag and Priority */
QLabel[class~="Badge"] {
    border-radius: 4px;
    padding: 2px 6px;
    font-size: 11px;
    font-weight: bold;
}
QLabel[class~="Priority高"] {
    background-color: rgba(243, 139, 168, 0.15);
    color: #f38ba8;
    border: 1px solid rgba(243, 139, 168, 0.3);
}
QLabel[class~="Priority中"] {
    background-color: rgba(249, 226, 175, 0.15);
    color: #f9e2af;
    border: 1px solid rgba(249, 226, 175, 0.3);
}
QLabel[class~="Priority低"] {
    background-color: rgba(137, 180, 250, 0.15);
    color: #89b4fa;
    border: 1px solid rgba(137, 180, 250, 0.3);
}
QLabel[class~="CategoryBadge"] {
    background-color: rgba(203, 166, 247, 0.15);
    color: #cba6f7;
    border: 1px solid rgba(203, 166, 247, 0.3);
}
QLabel[class~="DueDateBadge"] {
    background-color: rgba(180, 190, 254, 0.15);
    color: #b4befe;
    border: 1px solid rgba(180, 190, 254, 0.3);
}
QLabel[class~="DueDateOverdue"] {
    background-color: rgba(243, 139, 168, 0.2);
    color: #f38ba8;
    border: 1px solid rgba(243, 139, 168, 0.5);
    font-weight: bold;
}

/* Header bar */
QFrame#HeaderFrame {
    background-color: #11111b;
    border-bottom: 1px solid #313244;
    padding: 10px 20px;
}

/* Progress bar */
QProgressBar {
    border: 1px solid #313244;
    border-radius: 4px;
    text-align: center;
    background-color: #11111b;
    color: #cdd6f4;
    font-weight: bold;
}
QProgressBar::chunk {
    background-color: #cba6f7; /* Mauve */
    border-radius: 3px;
}
"""
