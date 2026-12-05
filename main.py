"""Menu-driven Personal Expense Tracker: Save the Piggy."""
from pathlib import Path
from expense_tracker import ExpenseTracker, CATEGORIES


def get_budget():
    while True:
        try:
            value = input("Enter monthly budget: ").strip()
            budget = float(value)
            if budget <= 0:
                print("Budget must be more than zero.")
                continue
            return budget
        except ValueError:
            print("Invalid budget. Enter a number greater than zero.")


def show_menu():
    print("\\n===== SAVE THE PIGGY =====")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Summary")
    print("4. Piggy's mood")
    print("5. My badges")
    print("6. Pie chart")
    print("0. Save and exit")


def main():
    budget = get_budget()
    try:
        tracker = ExpenseTracker(budget)
    except (ValueError, OSError) as error:
        print(f"Could not start tracker: {error}")
        return

    if tracker.expenses:
        print(f"Loaded {len(tracker.expenses)} saved expense(s).")
    else:
        print("No saved expenses found. Let's start a new month!")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                amount = input("Enter amount: ")
                category = input(f"Enter category ({', '.join(CATEGORIES)}): ")
                note = input("Enter note: ")
                tracker.add_expense(amount, category, note)
                print("Expense added.")
            elif choice == "2":
                df = tracker.show_expenses()
                if df.empty:
                    print("No expenses recorded yet.")
                else:
                    print(df.to_string(index=False))
            elif choice == "3":
                print(f"Total spent : {tracker.total_spent():.2f}")
                print(f"Money left : {tracker.money_left():.2f}")
                print(f"Budget used : {tracker.budget_used():.2f}%")
            elif choice == "4":
                mood, message = tracker.piggy_mood()
                print(f"Piggy is {mood}: {message}")
            elif choice == "5":
                earned = tracker.badges()
                print("Badges: " + (", ".join(earned) if earned else "No badges yet"))
            elif choice == "6":
                chart = tracker.create_pie_chart()
                print(f"Pie chart saved to: {chart}")
            elif choice == "0":
                saved = tracker.save_expenses()
                print(f"Expenses saved to: {saved}")
                print("Thank you for helping Piggy stay happy!")
                break
            else:
                print("Invalid choice. Please enter a number from 0 to 6.")
        except (ValueError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
