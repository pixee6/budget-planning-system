# Import pandas to work with CSV files
import pandas as pd

# This is the file path where our income CSV is saved
income_file_path = "income.csv"

# Load the income CSV file into a DataFrame (a table)
income_df = pd.read_csv(income_file_path)

# Turn the DataFrame into a dictionary, using 'IncomeID' as the main key
# This helps us find, edit or delete income entries by their ID
income_dict = income_df.to_dict(orient="record")
# Function to show all income records
def view_income(income_dict):
    print("\n--- All Income Records ---")
    for income_id in income_dict:
        print(income_id, income_dict[income_id])  # shows the ID and the full info

# Function to add new income data
def add_income(income_dict):
    print("\n--- Add New Income ---")#Add  some function to the main file so that when we add new income or new budget the user id and user name we dont have to add , wo pehle hi add ho wahan 
    
    income_id = input("Enter a new Income ID: ") #Agr user sirf income add kr rha hai to user add krne ki opton kiu a rhy hai ? 
    if any(str(i.get("IncomeID")) == income_id for i in income_df):
        print("This ID already exist!")
        return
    
    user_id = input("Enter your User ID:")
    matched_user = next((u for u in user_dict if str(u.get(UserID)) == user_id), None)
    if not matched_user:
        print("User not found. Please create an account First.")
        return
    
    user_name = matched_user["UserName"]
    amount = float(input("Enter Amount: "))
    source = input("Enter Source: ")

    new_income = {
        "IncomeID ": income_id,
         "UserID": user_id,
        "UserName": user_name,
        "Amount": amount,
        "Source": source
    }
        
    income_dict.append(new_income)  # adding new income data
    pd.DataFrame(income_dict).to_csv(income_file_path, index=False)
    print("Income added!")

# Function to update income amount (by ID)
def edit_income(income_dict):
    print("\n--- Edit Income ---")
    income_id = int(input("Enter the Income ID to edit: "))
    if income_id in income_dict:
        new_amount = float(input("Enter new Amount: "))
        income_dict[income_id]["Amount"] = new_amount
        print(" Income updated!")
    else:
        print(" That Income ID doesn't exist.")

# Function to delete an income entry
def delete_income(income_dict):
    print("\n--- Delete Income ---")
    income_id = int(input("Enter Income ID to delete: "))
    if income_id in income_dict:
        del income_dict[income_id]
        print(" Income deleted!")
    else:
        print(" That Income ID doesn't exist.")

# Main menu that keeps running until the user exits
while True:
    print("\nIncome Menu")
    print("1. View Income")
    print("2. Add Income")
    print("3. Edit Income")
    print("4. Delete Income")
    print("5. Exit")
    choice = input("Enter choice (1-5): ").strip()

    if choice == "1":
        view_income(income_dict)
    elif choice == "2":
        add_income(income_dict)
    elif choice == "3":
        edit_income(income_dict)
    elif choice == "4":
        delete_income(income_dict)
    elif choice == "5":
        print("👋Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 5.")
