# Dashboard
def dashboard(balance, spent, expense_data):
    print("\n--- Dashboard ---")
    print("Balance:", balance)
    print("Total Spent:", spent)
    print("-----------------\n")
    print("options either 1,2, 3 or 4")
    print("1. Change Balance")
    print("2. Add Expense")
    print("3. view expense data")
    print("4. Exit")

    try:
        task = int(input("Enter task: "))
    except ValueError:
        print("Invalid option. Please enter a number (1-4).")
        return balance, spent, expense_data
    
    if task == 1:
        balance = float(input("Enter new balance: "))
        print("Balance updated.")
        print("-----------------\n")
        return balance, spent, expense_data
    
    elif task == 2:
        balance, spent, expense_data = add_expense(balance, spent, expense_data)
        return balance, spent, expense_data
    
    elif task == 3:
        print("expense data:")
        print("Total spent:", spent)
        print("Expense data:")
        if expense_data:
            for expense in expense_data:
                print(expense)
        else:
            print("No expenses recorded yet.")
        print("-----------------\n")
        return balance, spent, expense_data
    
    elif task == 4:
        save_to_file(balance, spent, expense_data)
        print("Goodbye, Artie")
        quit()

    else:
        print("Invalid option.")
        return balance, spent, expense_data




def save_to_file(balance, spent, expense_data):
    """Save balance, total spent, and all expenses to a file"""
    filename = "budget_data.txt"
    try:
        with open(filename, 'w') as file:
            file.write("=== Budget Tracker Data ===\n\n")
            file.write(f"Current Balance: £{balance:.2f}\n")
            file.write(f"Total Spent: £{spent:.2f}\n\n")
            file.write("Expense History:\n")
            file.write("-" * 30 + "\n")
            if expense_data:
                for expense in expense_data:
                    file.write(f"{expense}\n")
            else:
                file.write("No expenses recorded yet.\n")
            file.write("-" * 30 + "\n")
        print(f"Data saved to {filename}")
    except Exception as e:
        print(f"Error saving to file: {e}")


def add_expense(balance, spent, expense_data):
    expense = float(input("Enter expense: £"))
    expense_metadata = input("what category was this expense: ")
    balance -= expense
    spent += expense
    expense_data.append(f"£{expense} - {expense_metadata}")
    print("balance updated")
    print("-----------------\n")
    return balance, spent, expense_data


# Login
def login():
    print("Welcome, please insert your credentials")
    login_name = input("First Name: ")
    login_password = input("Password: ")

    if login_name == "Artie" and login_password == "1234":
        print("Successfully logged in")
        balance = float(input("Enter current balance: "))
        return balance
    else:
        print("Login failed")
        quit()


# Main Program
print("Initialising budget tracker")

balance = login()
spent = 0
expense_data = []

while True:
    balance, spent, expense_data = dashboard(balance, spent, expense_data)