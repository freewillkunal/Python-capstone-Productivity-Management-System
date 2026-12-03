import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "tasks.csv"
CHARTS_DIR = "charts"
FIELDNAMES = [
    "Task_ID",
    "Task_Name",
    "Description",
    "Category",
    "Priority",
    "Due_Date",
    "Status",
    "Completion_Date",
]

VALID_PRIORITIES = {"High", "Medium", "Low"}
VALID_STATUSES = {"Pending", "In Progress", "Completed"}


def initialize_sample_data():
    """Creates tasks.csv with realistic sample records if the file does not exist."""
    if os.path.exists(FILE_NAME):
        return

    sample_tasks = [
        {
            "Task_ID": "1",
            "Task_Name": "Complete Python Assignment",
            "Description": "Finish OOP and file handling lab modules",
            "Category": "Academic",
            "Priority": "High",
            "Due_Date": "2026-12-05",
            "Status": "Completed",
            "Completion_Date": "2026-12-03",
        },
        {
            "Task_ID": "2",
            "Task_Name": "Prepare for Maths Test",
            "Description": "Revise linear algebra and probability chapters",
            "Category": "Academic",
            "Priority": "High",
            "Due_Date": "2026-12-06",
            "Status": "Pending",
            "Completion_Date": "",
        },
        {
            "Task_ID": "3",
            "Task_Name": "Complete ML Project",
            "Description": "Train and evaluate baseline classifier",
            "Category": "Project",
            "Priority": "Medium",
            "Due_Date": "2026-12-08",
            "Status": "In Progress",
            "Completion_Date": "",
        },
        {
            "Task_ID": "4",
            "Task_Name": "Read Philosophy Chapter",
            "Description": "Ethics and algorithmic decision making notes",
            "Category": "Personal",
            "Priority": "Low",
            "Due_Date": "2026-12-10",
            "Status": "Pending",
            "Completion_Date": "",
        },
        {
            "Task_ID": "5",
            "Task_Name": "Revise SQL Queries",
            "Description": "Practice joins, group by, and subqueries",
            "Category": "Academic",
            "Priority": "Medium",
            "Due_Date": "2026-12-07",
            "Status": "Completed",
            "Completion_Date": "2026-12-04",
        },
    ]
    save_tasks(sample_tasks)
    print(f"[Info] '{FILE_NAME}' not found. Created with 5 sample tasks.")


def load_tasks():
    """Loads tasks safely from CSV, handling missing files and corrupted rows."""
    tasks = []
    try:
        with open(FILE_NAME, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames != FIELDNAMES:
                raise ValueError("CSV header format is corrupted or invalid.")

            for line_num, row in enumerate(reader, start=2):
                try:
                    # Validate required fields and enums in stored records
                    if not row["Task_ID"] or not row["Task_Name"]:
                        raise ValueError("Missing Task ID or Name")
                    if row["Priority"] not in VALID_PRIORITIES:
                        raise ValueError(f"Invalid Priority '{row['Priority']}'")
                    if row["Status"] not in VALID_STATUSES:
                        raise ValueError(f"Invalid Status '{row['Status']}'")
                    datetime.strptime(row["Due_Date"], "%Y-%m-%d")

                    tasks.append(row)
                except ValueError as e:
                    print(f"[Warning] Skipping corrupted record on line {line_num}: {e}")

    except FileNotFoundError:
        print(f"[Warning] '{FILE_NAME}' not found. Starting with an empty task list.")
    except ValueError as e:
        print(f"[Error] Data file error: {e}")

    return tasks


def save_tasks(tasks):
    """Writes all task dictionaries back to tasks.csv."""
    try:
        with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(tasks)
    except OSError as e:
        print(f"[Error] Failed to save tasks to disk: {e}")


def validate_date(date_str):
    """Ensures date matches YYYY-MM-DD format."""
    datetime.strptime(date_str, "%Y-%m-%d")
    return date_str


def get_next_id(tasks):
    """Generates the next sequential Task ID."""
    if not tasks:
        return "1"
    existing_ids = [int(t["Task_ID"]) for t in tasks if t["Task_ID"].isdigit()]
    return str(max(existing_ids, default=0) + 1)


def add_task(tasks):
    print("\n--- Add New Task ---")
    try:
        name = input("Enter Task Name: ").strip()
        if not name:
            raise ValueError("Task name cannot be empty.")

        description = input("Enter Description: ").strip() or "No description"

        category = input("Enter Category (Academic / Project / Personal / Other): ").strip().title()
        if not category:
            category = "General"

        priority = input("Enter Priority (High / Medium / Low): ").strip().title()
        if priority not in VALID_PRIORITIES:
            raise ValueError("Invalid priority. Must be High, Medium, or Low.")

        due_date = input("Enter Due Date (YYYY-MM-DD): ").strip()
        validate_date(due_date)

        status = input("Enter Status (Pending / In Progress / Completed) [Default: Pending]: ").strip().title()
        if not status:
            status = "Pending"
        if status not in VALID_STATUSES:
            raise ValueError("Invalid status. Must be Pending, In Progress, or Completed.")

        completion_date = ""
        if status == "Completed":
            comp_input = input("Enter Completion Date (YYYY-MM-DD) [Leave blank for today]: ").strip()
            completion_date = validate_date(comp_input) if comp_input else datetime.today().strftime("%Y-%m-%d")

        new_task = {
            "Task_ID": get_next_id(tasks),
            "Task_Name": name,
            "Description": description,
            "Category": category,
            "Priority": priority,
            "Due_Date": due_date,
            "Status": status,
            "Completion_Date": completion_date,
        }
        tasks.append(new_task)
        save_tasks(tasks)
        print(f"[Success] Task '{name}' added with ID {new_task['Task_ID']}.")

    except ValueError as e:
        print(f"[Input Error] {e} Task was not added.")


def view_all_tasks(tasks):
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks available.")
        return

    header = f"{'ID':<4} | {'Task Name':<26} | {'Category':<10} | {'Priority':<8} | {'Due Date':<10} | {'Status':<12}"
    print("=" * len(header))
    print(header)
    print("-" * len(header))
    for t in tasks:
        print(
            f"{t['Task_ID']:<4} | {t['Task_Name'][:26]:<26} | {t['Category']:<10} | "
            f"{t['Priority']:<8} | {t['Due_Date']:<10} | {t['Status']:<12}"
        )
    print("=" * len(header))


def update_task(tasks):
    view_all_tasks(tasks)
    if not tasks:
        return

    task_id = input("\nEnter Task ID to update: ").strip()
    target = next((t for t in tasks if t["Task_ID"] == task_id), None)

    if not target:
        print(f"[Error] No task found with ID '{task_id}'.")
        return

    print(f"Updating '{target['Task_Name']}' (Press Enter to keep current value):")
    try:
        new_name = input(f"New Name [{target['Task_Name']}]: ").strip()
        if new_name:
            target["Task_Name"] = new_name

        new_desc = input(f"New Description [{target['Description']}]: ").strip()
        if new_desc:
            target["Description"] = new_desc

        new_cat = input(f"New Category [{target['Category']}]: ").strip().title()
        if new_cat:
            target["Category"] = new_cat

        new_prio = input(f"New Priority (High/Medium/Low) [{target['Priority']}]: ").strip().title()
        if new_prio:
            if new_prio not in VALID_PRIORITIES:
                raise ValueError("Invalid priority. Must be High, Medium, or Low.")
            target["Priority"] = new_prio

        new_due = input(f"New Due Date (YYYY-MM-DD) [{target['Due_Date']}]: ").strip()
        if new_due:
            validate_date(new_due)
            target["Due_Date"] = new_due

        new_status = input(f"New Status (Pending/In Progress/Completed) [{target['Status']}]: ").strip().title()
        if new_status:
            if new_status not in VALID_STATUSES:
                raise ValueError("Invalid status. Must be Pending, In Progress, or Completed.")
            target["Status"] = new_status
            if new_status == "Completed" and not target["Completion_Date"]:
                target["Completion_Date"] = datetime.today().strftime("%Y-%m-%d")
            elif new_status != "Completed":
                target["Completion_Date"] = ""

        save_tasks(tasks)
        print("[Success] Task updated successfully.")

    except ValueError as e:
        print(f"[Input Error] {e} Update aborted.")


def delete_task(tasks):
    view_all_tasks(tasks)
    if not tasks:
        return

    task_id = input("\nEnter Task ID to delete: ").strip()
    for i, t in enumerate(tasks):
        if t["Task_ID"] == task_id:
            removed = tasks.pop(i)
            save_tasks(tasks)
            print(f"[Success] Deleted task '{removed['Task_Name']}'.")
            return

    print(f"[Error] Task ID '{task_id}' not found.")


def search_task(tasks):
    if not tasks:
        print("\nNo tasks available to search.")
        return

    keyword = input("\nEnter keyword (Task Name, Category, Priority, or Status): ").strip().lower()
    if not keyword:
        print("[Error] Search keyword cannot be empty.")
        return

    matches = [
        t for t in tasks
        if keyword in t["Task_Name"].lower()
        or keyword in t["Description"].lower()
        or keyword in t["Category"].lower()
        or keyword in t["Priority"].lower()
        or keyword in t["Status"].lower()
    ]

    if not matches:
        print(f"No tasks matched '{keyword}'.")
    else:
        print(f"\nFound {len(matches)} matching task(s):")
        view_all_tasks(matches)


# ==========================================
# PHASE 3: PANDAS ANALYSIS & MATPLOTLIB CHARTS
# ==========================================

def view_productivity_report():
    try:
        if not os.path.exists(FILE_NAME):
            raise FileNotFoundError(f"'{FILE_NAME}' does not exist yet.")

        df = pd.read_csv(FILE_NAME)
        if df.empty:
            print("\n[Info] No tasks recorded yet. Add tasks to generate a report.")
            return

        total_tasks = len(df)
        completed_tasks = int((df["Status"] == "Completed").sum())
        pending_tasks = int((df["Status"] == "Pending").sum())
        in_progress_tasks = int((df["Status"] == "In Progress").sum())
        completion_rate = (completed_tasks / total_tasks) * 100

        print("\n========= PRODUCTIVITY REPORT =========")
        print(f"Total Tasks        : {total_tasks}")
        print(f"Completed Tasks    : {completed_tasks}")
        print(f"Pending Tasks      : {pending_tasks}")
        print(f"In Progress        : {in_progress_tasks}")
        print(f"Completion Rate    : {completion_rate:.1f}%")

        print("\nCategory-wise Total Tasks:")
        for cat, count in df["Category"].value_counts().items():
            print(f"  {cat:<15} : {count}")

        print("\nCategory-wise Completed Tasks:")
        completed_df = df[df["Status"] == "Completed"]
        if completed_df.empty:
            print("  None completed yet")
        else:
            for cat, count in completed_df["Category"].value_counts().items():
                print(f"  {cat:<15} : {count}")

        print("\nPriority-wise Distribution:")
        for prio in ["High", "Medium", "Low"]:
            count = int((df["Priority"] == prio).sum())
            print(f"  {prio:<15} : {count}")
        print("=======================================")

    except FileNotFoundError as e:
        print(f"[Error] {e}")
    except Exception as e:
        print(f"[Error] Failed to analyze tasks: {e}")


def generate_charts():
    try:
        if not os.path.exists(FILE_NAME):
            raise FileNotFoundError(f"'{FILE_NAME}' does not exist yet.")

        df = pd.read_csv(FILE_NAME)
        if df.empty:
            print("\n[Info] No tasks available to plot.")
            return

        os.makedirs(CHARTS_DIR, exist_ok=True)

        # 1. Pie Chart: Task Status Distribution (Completed vs Pending vs In Progress)
        status_counts = df["Status"].value_counts()
        plt.figure(figsize=(6, 6))
        plt.pie(
            status_counts,
            labels=status_counts.index,
            autopct="%1.1f%%",
            startangle=140,
            colors=["#4CAF50", "#FF9800", "#2196F3"],
        )
        plt.title("Task Status Distribution")
        plt.tight_layout()
        plt.savefig(os.path.join(CHARTS_DIR, "1_status_pie_chart.png"))
        plt.close()

        # 2. Bar Chart: Tasks by Category
        cat_counts = df["Category"].value_counts()
        plt.figure(figsize=(7, 5))
        cat_counts.plot(kind="bar", color="#3F51B5", edgecolor="black")
        plt.title("Tasks by Category")
        plt.xlabel("Category")
        plt.ylabel("Number of Tasks")
        plt.xticks(rotation=0)
        plt.grid(axis="y", linestyle="--", alpha=0.6)
        plt.tight_layout()
        plt.savefig(os.path.join(CHARTS_DIR, "2_category_bar_chart.png"))
        plt.close()

        # 3. Bar Chart: Tasks by Priority (Ordered High -> Medium -> Low)
        prio_order = ["High", "Medium", "Low"]
        prio_counts = df["Priority"].value_counts().reindex(prio_order, fill_value=0)
        plt.figure(figsize=(7, 5))
        prio_counts.plot(kind="bar", color=["#E53935", "#FB8C00", "#43A047"], edgecolor="black")
        plt.title("Tasks by Priority Level")
        plt.xlabel("Priority")
        plt.ylabel("Number of Tasks")
        plt.xticks(rotation=0)
        plt.grid(axis="y", linestyle="--", alpha=0.6)
        plt.tight_layout()
        plt.savefig(os.path.join(CHARTS_DIR, "3_priority_bar_chart.png"))
        plt.close()

        # 4. Line Chart: Task Completion Over Time
        completed_df = df[(df["Status"] == "Completed") & (df["Completion_Date"].notna())].copy()
        if not completed_df.empty:
            trend = completed_df.groupby("Completion_Date").size().sort_index()
            plt.figure(figsize=(8, 4.5))
            plt.plot(trend.index, trend.values, marker="o", linewidth=2, color="#00897B")
            plt.title("Task Completion Trend Over Time")
            plt.xlabel("Completion Date")
            plt.ylabel("Tasks Completed")
            plt.yticks(range(0, int(trend.max()) + 2))
            plt.grid(True, linestyle="--", alpha=0.6)
            plt.tight_layout()
            plt.savefig(os.path.join(CHARTS_DIR, "4_completion_trend_line_chart.png"))
            plt.close()

        print(f"\n[Success] All charts generated and saved inside '{CHARTS_DIR}/' folder:")
        for fname in sorted(os.listdir(CHARTS_DIR)):
            print(f"  - {os.path.join(CHARTS_DIR, fname)}")

    except FileNotFoundError as e:
        print(f"[Error] {e}")
    except Exception as e:
        print(f"[Error] Chart generation failed: {e}")


# ==========================================
# MAIN MENU LOOP
# ==========================================

def main():
    initialize_sample_data()
    tasks = load_tasks()

    while True:
        print("\n====================================")
        print("   PRODUCTIVITY MANAGEMENT SYSTEM")
        print("====================================")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Search Task")
        print("6. View Productivity Report")
        print("7. Generate Charts")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_all_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            search_task(tasks)
        elif choice == "6":
            view_productivity_report()
        elif choice == "7":
            generate_charts()
        elif choice == "8":
            print("Exiting Productivity Management System. Goodbye!")
            break
        else:
            print("[Invalid Choice] Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()