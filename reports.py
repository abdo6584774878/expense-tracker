import csv
import os
from expense_manager import load_expenses

# general reporting functions

def total_expenses(expenses):
    total = sum(expense_data["amount"] for expense_data in expenses.values())
    print(f"Total Expenses: {total}")

def expenses_by_category(expenses):
    category_totals = {}
    for expense_data in expenses.values():
        category = expense_data.get("category", "Uncategorized")
        category_totals[category] = category_totals.get(category, 0) + expense_data["amount"]
    
    print("Expenses by Category:")
    for category, total in category_totals.items():
        print(f"{category}: {total}")

def monthly_summary(expenses):
    monthly_totals = {}
    for expense_data in expenses.values():
        month = expense_data["date"][:7]  # Extract YYYY-MM
        monthly_totals[month] = monthly_totals.get(month, 0) + expense_data["amount"]
    
    print("Monthly Summary:")
    for month, total in monthly_totals.items():
        print(f"{month}: {total}")

def highest_expense(expenses):
    if not expenses:
        print("No expenses found.")
        return
    highest = max(expenses.values(), key=lambda x: x["amount"])
    print(f"Highest Expense: {highest['name']} - Amount: {highest['amount']} - Date: {highest['date']}")

def lowest_expense(expenses):
    if not expenses:
        print("No expenses found.")
        return
    lowest = min(expenses.values(), key=lambda x: x["amount"])
    print(f"Lowest Expense: {lowest['name']} - Amount: {lowest['amount']} - Date: {lowest['date']}")

# generate a report and save it to a CSV file

def export_to_csv(expenses=None):
    if expenses is None:
        expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return
    foldername = "reports"
    os.makedirs(foldername, exist_ok=True)
    filename = "expenses_report.csv"
    filepath = os.path.join(foldername, filename)
    fieldnames = ["id", "name", "amount", "date", "category"]
    with open(filepath, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for expense_id, expense_data in expenses.items():
            writer.writerow({
                "id": expense_id,
                "name": expense_data["name"],
                "amount": expense_data["amount"],
                "date": expense_data["date"],
                "category": expense_data.get("category", "Uncategorized")
            })
    print(f"Expenses report exported to {filepath}")