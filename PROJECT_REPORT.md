# Mini Project 3: Save the Piggy (Personal Expense Tracker)

## Problem
The purpose of this project is to help a student track monthly pocket money and understand where it is spent. A virtual pet named Piggy changes its mood based on the percentage of the budget used.

## Method
The application is built in Python using a menu loop and a separate user-defined module. The `ExpenseTracker` class stores expenses in a list of dictionaries. Expense categories are kept in a tuple. Pandas loads and saves the monthly CSV file, `datetime` records the current date, and Matplotlib creates a pie chart. Input validation and exception handling prevent invalid budgets, amounts and categories from being accepted.

## Results
The included sample CSV records a Food expense of 1800 with the note “Mess fee”. With a monthly budget of 3000, the total spent is 1800, money left is 1200, and 60% of the budget is used. Piggy's mood is therefore Okay and the message is “Keep an eye on it.” The First Step badge is earned.

## Conclusion
The project implements expense entry and display, monthly summary, Piggy mood, badges, CSV persistence and category-wise pie-chart visualization. It supports the assignment's five expense categories and handles incorrect input and a missing saved CSV file.
