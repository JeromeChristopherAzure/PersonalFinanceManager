from datetime import datetime

CATEGORIES = ["Food", "Transport", "Entertainment", "Shopping", "Other"]

def validate_amount(value):
    amount = float(value)
    if amount <= 0:
        raise ValueError("Amount must be positive")
    return amount

def validate_date(value):
    datetime.strptime(value, "%Y-%m-%d")
    return value

def validate_category(value):
    value = value.title()
    return value if value in CATEGORIES else "Other"
