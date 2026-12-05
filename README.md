# Save the Piggy – Personal Expense Tracker

A Python menu-driven monthly expense tracker with a virtual pet named Piggy. Piggy's mood changes according to the percentage of the monthly budget spent.

## Features
- Ask for a monthly budget (must be greater than zero)
- Add expenses with amount, category, note and today's date
- Display all expenses
- Calculate total spent, money left and budget percentage
- Show Piggy's mood: Happy, Okay, Worried or Broke
- Earn First Step, Record Keeper and Smart Saver badges
- Save/load expenses using a CSV file (one CSV per month)
- Draw a Matplotlib pie chart of spending by category
- Validate amounts and categories; handle a missing CSV file

## Piggy rules
| Budget used | Mood | Message |
|---|---|---|
| Below 50% | Happy | Great going! |
| 50% to below 80% | Okay | Keep an eye on it. |
| 80% to 100% | Worried | Slow down! |
| Above 100% | Broke | Piggy is empty! |

## Badges
- **First Step:** add the first expense.
- **Record Keeper:** add 10 or more expenses.
- **Smart Saver:** have 10 or more expenses and use less than 80% of the budget.

## Setup
Python 3.9+ is recommended.

```bash
pip install -r requirements.txt
python main.py
```

Enter a monthly budget when prompted. The program loads `data/expenses.csv` if it exists. Choose menu option 0 to save the expenses. Use one CSV file for one month.

## Project structure
```text
Save_The_Piggy_Project/
├── main.py
├── expense_tracker.py
├── requirements.txt
├── data/
│   ├── README.md
│   └── expenses.csv
├── charts/
├── screenshots/
└── PROJECT_REPORT.md
```

## Pie chart
The pie chart shows each expense category's share of total recorded spending. It is saved as `charts/spending_by_category.png`.

## Error handling
The program rejects non-numeric or non-positive budgets and expense amounts, invalid categories, and invalid menu choices. If the CSV file is missing, it starts with an empty expense list and creates the CSV when saved.
