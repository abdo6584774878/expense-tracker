
from datetime import datetime

def format_date(date_str):
    while True:
        try:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            return date_obj.strftime("%Y-%m-%d")
        
        except ValueError:
            print("Invalid date format. Please enter the date in YYYY-MM-DD format.")
            date_str = input("Enter the date of the expense (YYYY-MM-DD): ")


    