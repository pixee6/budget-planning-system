import pandas as pd

#First i create a folder and add all the csv files and their py files and open that folder in vs code
#NowI gave paths to the CSV files where user, income, and expense data is saved
user_file_path = "user.csv"
income_file_path = "income.csv"
expense_file_path = "expense.csv"

# Then I loaded all three CSVs into Python so I can use the data in this program
user_df = (user_file_path)
user_df = pd.read_csv(user_file_path)
user_dict = user_df.to_dict(orient="records")

income_df = (income_file_path)
income_df = pd.read_csv(income_file_path)
income_dict = income_df.set_index("IncomeID").to_dict("index")

expense_df = (expense_file_path)
expense_df = pd.read_csv(expense_file_path)
if "Catergory" in expense_df.columns:
    expense_df.rename(columns={"Catergory": "Category"}, inplace=True)
expense_dict = expense_df.to_dict(orient="records")

#using this function to save all the updating or editings again in csv file
# ---------- Helper Function ----------
def save_income_data():
    updated_df = pd.DataFrame.from_dict(income_dict, orient="index")
    updated_df.index.name = "IncomeID"
    updated_df.to_csv(income_file_path)
    print("All income changes have been saved.")

#i just added all the functions that we use to add , delete or edit user , income and expense accordingly
# ---------------- USER FUNCTIONS ----------------

def add_user():
    print("\n---Add New User---")
    new_id = int(input("Enter the new User ID:"))
    for user in user_dict:
        if user["UserID"] == new_id:
            print("Sorry, this ID already exists.")
            return
    new_name = input("Enter new user name:")
    user_dict.append({"UserID": new_id, "UserName": new_name})
    pd.DataFrame(user_dict).to_csv(user_file_path, index=False)
    print("User added successfully!.\n")
    print(f"Welcome, {new_name}!")

def delete_user():
    print("\n---Delete User---")
    delete_id = int(input("Enter the User ID to delete:"))
    for user in user_dict:
        if user["UserID"] == delete_id:
            user_dict.remove(user)
            pd.DataFrame(user_dict).to_csv(user_file_path, index=False)
            print("User deleted successfully.\n")
            return
    print("User ID not found.")

def view_users():
    print("\n---Current Users---")
    df = pd.read_csv(user_file_path)
    print(df,"\n")

# ---------------- INCOME FUNCTIONS ----------------

def view_income(income_dict):
    print("\n--- All Income Records ---")
    for income_id in income_dict:
        print(income_id, income_dict[income_id])

def add_income(income_dict):
    print("\n--- Add New Income ---")
    income_id = int(input("Enter a new Income ID: "))
    if income_id in income_dict:
        print("This ID already exists! Try another one.")
        return
    user_id = int(input("Enter User ID: "))
    user_name = input("Enter User Name: ").strip()
    amount = float(input("Enter Amount: "))
    source = input("Enter Source: ").strip()
    income_dict[income_id] = {
        "UserID": user_id,
        "UserName": user_name,
        "Amount": amount,
        "Source": source
    }
    print(" New income added!")

def edit_income(income_dict):
    print("\n--- Edit Income ---")
    income_id = int(input("Enter the Income ID to edit: "))
    if income_id in income_dict:
        new_amount = float(input("Enter new Amount: "))
        income_dict[income_id]["Amount"] = new_amount
        print(" Income updated!")
    else:
        print(" That Income ID doesn't exist.")

def delete_income(income_dict):
    print("\n--- Delete Income ---")
    income_id = int(input("Enter Income ID to delete: "))
    if income_id in income_dict:
        del income_dict[income_id]
        print(" Income deleted!")
    else:
        print(" That Income ID doesn't exist.")

# ---------------- EXPENSE FUNCTIONS ----------------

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
        categories = ["Rent", "Transport", "Groceries", "Entertainment"]
        for category in categories:
            try:
                limit = float(input(f"Enter budget limit for {category}: "))
                budget_entry = {
                    "UserID": user_id,
                    "UserName": user_name,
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
        print("User not found. Please check your user ID and try again")

# ---------------- MENUS ----------------
# This is the main menu of the whole application that joins everything together

def main_menu():
    while True:
        print("\n--- Budget Planning System ---")
        print("1. User Management")
        print("2. Income Menu")
        print("3. Expense Menu")
        print("4. Exit")
        choice = input("Choose an option (1–4): ")

        if choice == "1":
            user_menu()
        elif choice == "2":
            income_menu()
        elif choice == "3":
            expense_menu()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid input. Try again.")

# This is the user management menu and i have to define user_menu() , income_menu(), and expense_menu()

def user_menu():
    while True:
        print("\n--- User Menu ---")
        print("1. Add User")
        print("2. Delete User")
        print("3. View All Users")
        print("4. Exit User Menu")
        choice = input("Enter your choice (1–4): ")

        if choice == "1":
            add_user()
        elif choice == "2":
            delete_user()
        elif choice == "3":
            view_users()
        elif choice == "4":
            print("Exiting User Menu...")
            break
        else:
            print("Invalid choice. Try again.")

# This is the income section menu

def income_menu():
    while True:
        print("\n--- Income Menu ---")
        print("1. View All Income")
        print("2. Add New Income")
        print("3. Edit Income")
        print("4. Delete Income")
        print("5. Back to Main Menu") #i added back to main menu because when i work with exit it exits
        # the whole programe an thats not looked good 
        choice = input("Enter your choice (1–5): ")

        if choice == "1":
            view_income(income_dict)
        elif choice == "2":
            add_income(income_dict)
        elif choice == "3":
            edit_income(income_dict)
        elif choice == "4":
            delete_income(income_dict)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")

# This is the expense section menu

def expense_menu():
    while True:
        print("\n--- Expense Menu ---")
        print("1. View Expenses")
        print("2. Add Expense")
        print("3. Delete Expense")
        print("4. Set Budget")
        print("5. Back to Main Menu")
        choice = input("Enter your choice (1–5): ")

        if choice == "1":
            expense_view()
        elif choice == "2":
            expense_add()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            expense_budget()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Try again.")

# This tells Python to run the main menu first when the program starts
if __name__ == "__main__":
    main_menu()