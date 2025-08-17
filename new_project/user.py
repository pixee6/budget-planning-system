import pandas as pd
user_file_path = "user.csv"
user_df = (user_file_path)

try:
    user_df = pd.read_csv(user_file_path)
    user_dict = user_df.to_dict(orient="records")

except FileNotFoundError:
    user_dict = []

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

while True:
    print("User Menu")
    print("1. Add User")
    print("2. Delete User")
    print("3. View All Users")
    print("4. Exit")

    choice = input("Enter your choice(1-4):")
    if choice == "1":
        add_user()
    elif choice == "2":
        delete_user()
    elif choice == "3":
        view_users()
    elif choice == "4":
        print("Thank you for using the Budget planning system. Goodbye!")
        break
    else:
        print("Invalid choice. please enter a number between 1 and 4.")