import csv
from pathlib import Path
from src.expense import Expense
import shutil
import time

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

FILE_PATH = DATA_DIR / "expenses.csv"
BACKUP_DIR = DATA_DIR / "backups"
BACKUP_DIR.mkdir(exist_ok=True)

def load_expenses():
    expenses = []
    if not FILE_PATH.exists():
        return expenses

    with open(FILE_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            expenses.append(
                Expense(
                    amount=row["Amount"],
                    category=row["Category"],
                    date=row["Date"],
                    description=row["Description"]
                )
            )
    return expenses

def save_expenses(expenses):
    with open(FILE_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Category", "Amount", "Description"])
        for e in expenses:
            writer.writerow([e.date, e.category, e.amount, e.description])

def backup_data():
    if not FILE_PATH.exists():
        return None
    backup_file = BACKUP_DIR / f"expenses_backup_{int(time.time())}.csv"
    shutil.copy(FILE_PATH, backup_file)
    return backup_file
