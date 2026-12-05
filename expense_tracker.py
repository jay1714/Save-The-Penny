"""Expense-tracking logic for Save the Piggy."""
from datetime import date
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")
CSV_COLUMNS = ["date", "amount", "category", "note"]


class ExpenseTracker:
    """Stores monthly expenses and calculates Piggy's mood and badges."""

    def __init__(self, budget, csv_file="data/expenses.csv"):
        try:
            self.budget = float(budget)
        except (TypeError, ValueError):
            raise ValueError("Budget must be a valid number.")
        if self.budget <= 0:
            raise ValueError("Monthly budget must be more than zero.")
        self.csv_file = Path(csv_file)
        self.expenses = []
        self.load_expenses()

    def load_expenses(self):
        """Load existing expense rows; a missing CSV starts a new month."""
        if not self.csv_file.exists():
            self.expenses = []
            return
        try:
            df = pd.read_csv(self.csv_file)
            if not set(CSV_COLUMNS).issubset(df.columns):
                raise ValueError("CSV file has an unexpected format.")
            self.expenses = df[CSV_COLUMNS].fillna("").to_dict("records")
            for item in self.expenses:
                item["amount"] = float(item["amount"])
        except pd.errors.EmptyDataError:
            self.expenses = []
        except (OSError, pd.errors.ParserError, KeyError, TypeError) as exc:
            raise ValueError(f"Could not load expense file: {exc}") from exc

    def add_expense(self, amount, category, note):
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            raise ValueError("Amount must be a valid number.")
        if amount <= 0:
            raise ValueError("Expense amount must be more than zero.")
        selected = str(category).strip().title()
        if selected not in CATEGORIES:
            raise ValueError("Wrong category. Choose Food, Travel, Study, Fun or Other.")
        self.expenses.append({
            "date": date.today().isoformat(),
            "amount": round(amount, 2),
            "category": selected,
            "note": str(note).strip()
        })

    def show_expenses(self):
        return pd.DataFrame(self.expenses, columns=CSV_COLUMNS)

    def total_spent(self):
        return sum(float(item["amount"]) for item in self.expenses)

    def money_left(self):
        return self.budget - self.total_spent()

    def budget_used(self):
        return self.total_spent() / self.budget * 100

    def piggy_mood(self):
        used = self.budget_used()
        if used < 50:
            return "Happy", "Great going!"
        if used < 80:
            return "Okay", "Keep an eye on it."
        if used <= 100:
            return "Worried", "Slow down!"
        return "Broke", "Piggy is empty!"

    def badges(self):
        earned = []
        count = len(self.expenses)
        if count >= 1:
            earned.append("First Step")
        if count >= 10:
            earned.append("Record Keeper")
        if count >= 10 and self.budget_used() < 80:
            earned.append("Smart Saver")
        return earned

    def save_expenses(self):
        self.csv_file.parent.mkdir(parents=True, exist_ok=True)
        df = self.show_expenses()
        df.to_csv(self.csv_file, index=False)
        return self.csv_file

    def create_pie_chart(self, output_file="charts/spending_by_category.png"):
        if not self.expenses:
            raise ValueError("Add at least one expense before creating a pie chart.")
        self.csv_file.parent.mkdir(parents=True, exist_ok=True)
        destination = Path(output_file)
        destination.parent.mkdir(parents=True, exist_ok=True)
        df = self.show_expenses()
        totals = df.groupby("category")["amount"].sum().sort_values(ascending=False)
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.pie(totals.values, labels=totals.index, autopct="%1.1f%%",
               startangle=90)
        ax.set_title("Monthly Spending by Category")
        fig.tight_layout()
        fig.savefig(destination, dpi=160)
        plt.close(fig)
        return destination
