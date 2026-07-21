
import uuid
import pandas as pd
from helpers import format_date
import json
import os
import uuid


File_NAME = "expenses.json"
def load_expenses():
    if os.path.exists(File_NAME):
        with open(File_NAME, "r") as file:
            return json.load(file)
    return {}

def save_expenses(expenses):
    with open(File_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


#add expenses

def add_expense(expenses):
    expenses = load_expenses()
    expense_name = input("Enter the name of the expense: ")
    expense_amount = float(input("Enter the amount of the expense: "))
    expense_date = format_date(input("Enter the date of the expense (YYYY-MM-DD): "))
    expense_id = str(uuid.uuid4())[0:8]
    expenses[expense_id] = {
        "name": expense_name,
        "amount": expense_amount,
        "date": expense_date
    }
    save_expenses(expenses)
    print(f"Expense '{expense_name}' added successfully!")

#view expenses

def view_expenses(expenses=None):
    if expenses is None:
        expenses = load_expenses()
    if not expenses:
        print("No expenses found.")
        return
    df = pd.DataFrame.from_dict(expenses, orient='index')
    df.index.name = 'id'
    df = df.reset_index()
    column_order = ['id', 'name', 'amount', 'date']
    df = df[column_order]
    print("\n"+"="*50)
    print(df.to_string(index=False))
    print("="*50+"\n")
    

def edit_expense(expenses):
    expenses = load_expenses()
    expense_name = input("Enter the name of the expense to edit: ")
    for expense_id, expense_data in expenses.items():
        if expense_data["name"] == expense_name:
            new_amount = float(input("Enter the new amount of the expense: "))
            new_date = format_date(input("Enter the new date of the expense (YYYY-MM-DD): "))
            expenses[expense_id]["amount"] = new_amount
            expenses[expense_id]["date"] = new_date
            save_expenses(expenses)
            print(f"Expense '{expense_name}' updated successfully!")
            return
    print(f"Expense '{expense_name}' not found.")

# Delete expenses

def delete_expense(expenses):
    expenses = load_expenses()
    expense_name = input("Enter the name of the expense to delete: ")
    for expense_id, expense_data in expenses.items():
        if expense_data["name"] == expense_name:
            del expenses[expense_id]
            save_expenses(expenses)
            print(f"Expense '{expense_name}' deleted successfully!")
            return
    print(f"Expense '{expense_name}' not found.")

# search expenses

def search_expenses(expenses):
    expenses = load_expenses()
    search_term = input("Enter the name of the expense to search: ")
    found_expenses = {
        expense_id: expense_data for expense_id, expense_data in expenses.items() if search_term.lower() in expense_data["name"].lower()
    }
    
    if found_expenses:
        print("Search Results:")
        for expense_id, expense_data in found_expenses.items():
            print(f"id: {expense_id}, Name: {expense_data['name']}, Amount: {expense_data['amount']}, Date: {expense_data['date']}")
    else:
        print(f"No expenses found matching '{search_term}'.")