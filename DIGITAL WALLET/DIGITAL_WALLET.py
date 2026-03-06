import json
import os

def initialize_database():
    if not os.path.exists("database.json"):
        with open("database.json", "w") as file:
            json.dump({"users": {}}, file, indent=4)

def load_data():
    with open("database.json", "r") as file:
        return json.load(file)

def save_data(data):
    with open("database.json", "w") as file:
        json.dump(data, file, indent=4)

def sign_up():
    data = load_data()
    username = input("Enter username: ")
    password = input("Enter password: ")

    try:
        balance = float(input("Enter initial balance: "))
    except ValueError:
        print("Invalid balance!")
        return

    if username in data["users"]:
        print("Username already exists!")
        return

    data["users"][username] = {"password": password, "balance": balance}
    save_data(data)
    print("Account created successfully!")

def log_in():
    data = load_data()
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if username in data["users"]:
        if data["users"][username]["password"] == password:
            print("Login successful!")
            return username
    
    print("Invalid username or password!")
    return None

def deposit(username):
    data = load_data()
    try:
        amount = float(input("Enter amount to deposit: "))
        if amount <= 0:
            print("Amount must be positive!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    data["users"][username]["balance"] += amount
    save_data(data)
    print("Deposit successful!")
    print("Current balance:", data["users"][username]["balance"])

def withdraw(username):
    data = load_data()
    try:
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Amount must be positive!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    if amount > data["users"][username]["balance"]:
        print("Insufficient balance!")
        return

    data["users"][username]["balance"] -= amount
    save_data(data)
    print("Withdrawal successful!")
    print("Current balance:", data["users"][username]["balance"])

def transfer(username):
    data = load_data()
    receiver = input("Enter receiver username: ").strip()
    if receiver not in data["users"]:
        print("Receiver does not exist!")
        return

    try:
        amount = float(input("Enter amount to transfer: "))
        if amount <= 0:
            print("Amount must be positive!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    if amount > data["users"][username]["balance"]:
        print("Insufficient balance!")
        return

    data["users"][username]["balance"] -= amount
    data["users"][receiver]["balance"] += amount
    save_data(data)
    print("Transfer successful!")
    print("Your current balance:", data["users"][username]["balance"])

def show_balance(username):
    data = load_data()
    print("\n== ACCOUNT INFO ==")
    print("Username:", username)
    print("Balance:", data["users"][username]["balance"])

initialize_database()

while True:
    print("\n== Digital Wallet ==")
    print("1- Sign up")
    print("2- Log in")
    print("3- Exit")

    choice = input("Choose option: ")

    if choice == "1":
        sign_up()
    elif choice == "2":
        user = log_in()
        if user:
            while True:
                print(f"\n----- Dashboard ({user}) -----")
                print("1- Deposit")
                print("2- Withdraw")
                print("3- Transfer")
                print("4- Show Balance")
                print("5- Logout")

                option = input("Choose option: ")

                if option == "1":
                    deposit(user)
                elif option == "2":
                    withdraw(user)
                elif option == "3":
                    transfer(user)
                elif option == "4":
                    show_balance(user)
                elif option == "5":
                    print("Logged out successfully!")
                    break
                else:
                    print("Invalid choice!")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
