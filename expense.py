from dataclasses import dataclass
from datetime import datetime

@dataclass
class Expense:
    amount: float
    category: str
    date: str
    description: str

    def __post_init__(self):
        self.amount = float(self.amount)
        datetime.strptime(self.date, "%Y-%m-%d")

    def __str__(self):
        return f"{self.date} | {self.category} | ₹{self.amount:.2f} | {self.description}"
