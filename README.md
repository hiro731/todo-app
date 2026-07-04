# 🎯 Antigravity ToDo

A premium, modern desktop ToDo application built natively for Linux using Python 3, PySide6 (Qt6), and SQLite database persistence. Featuring a sleek dark UI (inspired by the Catppuccin Mocha color palette), smooth micro-animations, high-contrast inputs, and system tray integration.

## ✨ Features

- **Premium Dark Design**: Fully custom widgets styled using Qt Style Sheets (QSS) with smooth hover effects, rounded corners, and a unified Catppuccin Mocha aesthetic.
- **High-Contrast Text**: Text inputs and forms are optimized with deep dark backgrounds and bright white characters. Placeholders are clearly legible.
- **Categorization**: Group tasks dynamically into categories (e.g. Work, Personal, Shopping). Easily create new ones directly from the edit drawer.
- **Priority & Due Dates**: Color-coded badges to indicate low, medium, or high priority tasks. Highlights overdue tasks in warning colors automatically.
- **Dynamic Sorting & Filtering**:
  - Filter tasks by Navigation Tabs: All, Today, Upcoming, Overdue, or Completed.
  - Sort dynamically by Due Date, Priority, or Name.
- **Instant Search**: As-you-type fuzzy searching filters titles and descriptions instantly.
- **Optimized Window & Tray Behaviors**:
  - **Close Button (X)**: Quits and exits the application cleanly.
  - **Minimize to Tray Button**: Located in the top header bar, this button hides the window into the system tray.
  - **Tray Icon Action**: Double-clicking the tray icon instantly restores the window. It also performs background due-task notification checks on startup.

## 🚀 Quick Start

Ensure you have **python3** and **curl** installed on your Linux system.

1. **Install dependencies and create virtual environment**:
   If you have the `uv` tool installed, simply run:
   ```bash
   uv venv .venv
   uv pip install -r requirements.txt
   ```

2. **Run the Application**:
   Run the launcher script directly:
   ```bash
   ./run.sh
   ```

## 🛠️ Project Structure

- `todo/`
  - `database.py`: SQLite connection and query methods (CRUD).
  - `styles.py`: Full QSS stylesheets defining the visual language of the app.
  - `widgets/`
    - `task_card.py`: Dynamic task container with completion checkbox and hover controls.
    - `input_panel.py`: Collapsible drawer form to create or edit tasks.
    - `sidebar.py`: Left panel with filtering tabs, category selector, and progress tracker.
  - `main_window.py`: Combines widgets, tray icon, and handles event signals.
- `run.sh`: Convenient executable command to run the desktop application.
- `requirements.txt`: Frozen Python dependencies.

## 🧪 Running Tests

A suite of unit tests is included to verify database schema operations and queries. To run the tests, execute:

```bash
.venv/bin/python3 -m unittest discover -s tests
```
