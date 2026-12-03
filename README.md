# Productivity Management System (Python Capstone Project)

A menu-driven command-line Productivity Management System built in Python to help students and professionals organize daily tasks, persist records using CSV file handling, validate inputs via structured exception handling, and generate statistical summaries and visual productivity insights using **Pandas** and **Matplotlib**.

---

## Project Overview

This application serves as an integrated task tracker and productivity analyzer designed around five modular phases:
1. **Task Management Design & Planning:** Structured schema tracking task metadata, categories, priority levels, deadlines, and completion timestamps.
2. **Task Implementation & File Storage:** Full CRUD (Create, Read, Update, Delete) and keyword search operations backed by persistent `tasks.csv` storage.
3. **Productivity Analysis & Visualization:** Automated computation of completion rates, status distributions, and category/priority breakdowns using Pandas, paired with four Matplotlib visual charts.
4. **Testing & Exception Handling:** Defensive validation against malformed dates, invalid priority/status values, missing CSV files, corrupted records, and invalid menu selections.
5. **Documentation & Reporting:** Complete execution traces, test case verification, and visual analytics.

---

## Features

- **Add New Task:** Records task name, description, category (`Academic`, `Project`, `Personal`, etc.), priority (`High`, `Medium`, `Low`), due date (`YYYY-MM-DD`), status (`Pending`, `In Progress`, `Completed`), and completion date.
- **View All Tasks:** Displays a clean, formatted tabular view of all stored tasks.
- **Update Task:** Allows partial updates to any task field and automatically sets or clears `Completion_Date` when task status changes.
- **Delete Task:** Removes unwanted tasks by `Task_ID` and syncs changes immediately to disk.
- **Search Task:** Case-insensitive keyword search across task names, descriptions, categories, priorities, and statuses.
- **View Productivity Report:** Uses Pandas to calculate total tasks, completed/pending/in-progress counts, overall completion percentage, category-wise breakdown, and priority-wise distribution.
- **Generate Charts:** Exports four high-resolution PNG charts into the `charts/` directory:
  1. `1_status_pie_chart.png` — Task Status Distribution (Pie Chart)
  2. `2_category_bar_chart.png` — Tasks by Category (Bar Chart)
  3. `3_priority_bar_chart.png` — Tasks by Priority Level (Bar Chart)
  4. `4_completion_trend_line_chart.png` — Task Completion Trend Over Time (Line Chart)

---

## Repository Structure

```text
productivity-management-system/
├── main.py                              # Complete Python application (CRUD, Pandas, Matplotlib, Validation)
├── tasks.csv                            # Persistent CSV storage for task records
├── charts/                              # Generated Matplotlib visualizations (.png)
│   ├── 1_status_pie_chart.png
│   ├── 2_category_bar_chart.png
│   ├── 3_priority_bar_chart.png
│   └── 4_completion_trend_line_chart.png
└── README.md                            # Project documentation and setup guide
```

---

## Prerequisites & Installation

- **Python 3.8+**
- **Pandas** and **Matplotlib**

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/productivity-management-system.git
   cd productivity-management-system
   ```

2. Install required dependencies:
   ```bash
   pip install pandas matplotlib
   ```

3. Run the application:
   ```bash
   python3 main.py
   ```
   *(On first run, if `tasks.csv` does not exist, the system automatically initializes it with 5 sample student tasks.)*

---

## Data Schema (`tasks.csv`)

| Column Name | Data Type | Validation Rule / Allowed Values |
| :--- | :--- | :--- |
| `Task_ID` | String (Numeric) | Auto-incremented unique identifier (`"1"`, `"2"`, ...) |
| `Task_Name` | String | Required; non-empty |
| `Description` | String | Optional; defaults to `"No description"` |
| `Category` | String | Title-cased category (e.g., `Academic`, `Project`, `Personal`) |
| `Priority` | String | Must be `High`, `Medium`, or `Low` |
| `Due_Date` | String (Date) | Must follow strict `YYYY-MM-DD` format |
| `Status` | String | Must be `Pending`, `In Progress`, or `Completed` |
| `Completion_Date` | String (Date) | `YYYY-MM-DD` when `Status == "Completed"`, otherwise empty |

---

## Author

- **Name:** Kunal Pal
- **Program:** BCA (AI & Data Science) — 1st Year, K.R. Mangalam University