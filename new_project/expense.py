import pandas as pd

expense_file_path = "expense.csv"  # I changed the file path to a simple one because long custom paths won't work on other laptops

try:
    expense_df = pd.read_csv(expense_file_path)

    # This part checks if someone typed "Catergory" by mistake and renames it to "Category" instead of using the drop thing 
    # Because drop will remove the full column and data will be lost, but rename only changes the name so that we will not accidently loose the whole column
    if "Catergory" in expense_df.columns:
        expense_df.rename(columns={"Catergory": "Category"}, inplace=True)
        expense_df.to_csv(expense_file_path, index=False)

    expense_dict = expense_df.to_dict(orient='records') #so i change after correcting the column name 

except FileNotFoundError: #i add this line because if the file path wa wrong it will not crash my code and shows the big red errors 
    print("Expense file not found. Please check the file name or path.")

def expense_view():
    user_id = input("Enter your user ID: ")
    user_name = input("Enter your user name: ")

    if any(str(user["UserID"]) == user_id and user["UserName"].lower() == user_name.lower() for user in expense_dict):
        print("---**    Here are your expenses    **---")
        user_expenses = [expense for expense in expense_dict if str(expense["UserID"]) == user_id]
        df = pd.DataFrame(user_expenses)
        print(df)
    else:
        print("User not found. Please check your user ID and try again")

def expense_add():
    user_id = input("Enter your user ID: ")
    user_name = input("Enter your user name: ")

    if any(str(user["UserID"]) == user_id and user["UserName"].lower() == user_name.lower() for user in expense_dict):
        expense_id = input("Enter the expense ID: ")
        amount = int(input("Enter the amount: "))
        category = input("Enter the expense category: ").capitalize()

        # I fixed this part so it doesn't allow the same expense id and category to be added again (your code was checking in reverse)
        if not any(str(expense["UserID"]) == str(user_id) and str(expense["ExpenseID"]) == str(expense_id) and expense["Category"].lower() == category.lower() for expense in expense_dict):
            expense = {
                "UserID": user_id,
                "UserName": user_name,
                "ExpenseID": expense_id,
                "Amount": amount,
                "Category": category
            }
            expense_dict.append(expense)
            df = pd.DataFrame(expense_dict)
            df.to_csv(expense_file_path, index=False)
            print("Expense added successfully")
        else:
            print("This expense already exists. Please use a different Expense ID or category.")
    else:
        print("User not found. Please check your user ID and try again")

def delete_expense():
    user_id = input("Enter your user ID: ")
    user_name = input("Enter your user name: ")

    if any(str(user["UserID"]) == user_id and user["UserName"].lower() == user_name.lower() for user in expense_dict):
        expense_id = input("Enter the expense ID to delete: ")

        # I didn't change this part, just added formatting and spacing
        if any(str(expense["ExpenseID"]) == expense_id and str(expense["UserID"]) == user_id for expense in expense_dict):
            expense_dict[:] = [expense for expense in expense_dict if not (
                str(expense["ExpenseID"]) == expense_id and str(expense["UserID"]) == user_id)]
            print("Expense deleted successfully.")
            df = pd.DataFrame(expense_dict)
            df.to_csv(expense_file_path, index=False)
        else:
            print("Expense ID not found. Please check and try again")
    else:
        print("User not found. Please check your user ID and try again")

def expense_budget():
    user_id = input("Enter your user ID: ")
    user_name = input("Enter your user name: ")

    if any(str(user["UserID"]) == user_id and user["UserName"].lower() == user_name.lower() for user in expense_dict):
        print("Set your budget for different categories.")

        # This list is new – I made it so you can ask all 4 types without repeating the same code 4 times
        categories = ["Rent", "Transport", "Groceries", "Entertainment"]

        for category in categories:
            try:
                limit = float(input(f"Enter budget limit for {category}: "))  # This asks budget for each category

                budget_entry = {
                    "UserID": user_id,
                    "UserName": user_name,
                     # I created a fake ExpenseID using the first 2 letters of the category + user ID so we can tell it's for budget
                    # We need it because every row must have a unique ExpenseID, and this also helps to separate budget entries from normal expenses
                    "ExpenseID": f"B-{category[:2]}{user_id}", 
                    "Amount": 0,
                    "Category": category,
                    "BudgetLimit": limit
                }
                expense_dict.append(budget_entry)
            except ValueError:
                print("Invalid input. Budget must be a number.")

        df = pd.DataFrame(expense_dict)
        df.to_csv(expense_file_path, index=False)
        print("Budgets have been saved.")
    else:
        print("User not found. Please check your user ID and try again.")

def main_menu():
    while True:
        print("\nMy Expenses")
        print("1. View all Expenses")
        print("2. Add new expense")
        print("3. Delete expense")
        print("4. Set Budget")  # This option was not working in original because function was missing
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            expense_view()
        elif choice == "2":
            expense_add()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            expense_budget()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()
