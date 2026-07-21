
#initialize the app expenses tracker

from expense_manager import add_expense, view_expenses, load_expenses, save_expenses, edit_expense, delete_expense, search_expenses
from reports import expenses_by_category, total_expenses, monthly_summary, highest_expense, lowest_expense, export_to_csv




expenses = load_expenses()
print("Welcome to the Expenses Tracker App!")
print("You can add, view, and delete your expenses.")
while True:
   print(
    "1. Add Expense\n" \
    "2. View Expenses\n" \
    "3. Edit Expense\n" \
    "4. Delete Expense\n" \
    "5. Search Expenses\n" \
    "6. Reports\n" \
    "7. Save\n" \
    "8. Exit"
   )
   user_choice = input("Please select an option (1-8): ")
   if user_choice not in [str(i) for i in range(1, 9)]:
         print("Invalid option. Please select a valid option (1-8).")
         continue
   if user_choice == "1":
    add_expense(expenses)
   elif user_choice == "2":
    view_expenses(expenses)

   elif user_choice == "3":
    edit_expense(expenses)
   elif user_choice == "4":
       delete_expense(expenses)
   elif user_choice == "5":
       search_expenses(expenses)
   elif user_choice == "6":
       print("Generating reports...")
       total_expenses(expenses)
       expenses_by_category(expenses)
       monthly_summary(expenses)
       highest_expense(expenses)
       lowest_expense(expenses)
       export_to_csv(expenses)
   elif user_choice == "7":
       save_expenses(expenses)
       print("Expenses saved successfully!")
   elif user_choice == "8":
       print("Exiting the Expenses Tracker App. Goodbye!")
       break