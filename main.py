# ==================================
# Imports
# ==================================

import datetime as dt
import json
import os

# ==================================
# Menu Options
# ==================================

OPTIONS = {
    1: "Record Financial Event",
    2: "View Portfolio",
    3: "View Cash Flow",
    4: "Refresh Market Data",
    5: "Manage Accounts",
    6: "Exit"
}

RECORD_EVENT_OPTIONS = {
    1: "Deposit",
    2: "Withdraw",
    3: "Buy Stock",
    4: "Sell Stock",
}

MANAGE_ACCOUNTS_OPTIONS = {
    1: "Create Account",
    2: "View Accounts",
    3: "Delete Account"
}

ACCOUNT_TYPES_OPTIONS = {
    1: "Checking",
    2: "Savings",
}

# ==================================
# Main Program
# ==================================

def main():
    account_data = load_accounts()
    print(account_data)

    print(
        "==================================\n"
        "    Financial Operating System    \n"
        "==================================\n\n"
    )
    
    while True:
        display_options(OPTIONS)
        choice = get_user_choice(OPTIONS)
        status = handle_choice(choice, account_data)
        print(f"status is set to {status}.")
        if status == "exit":
            break


# ==================================
# Menu Display Functions
# ==================================

def display_options(options):

    for n in options:
        print(f"{n}. {options[n]}")


# ==================================
# User Input Functions
# ==================================

def get_user_choice(entry):

    # Loop until a valid number is entered
    while True:
        try:
            choice = int(input("Please choose an option by entering a number above:"))

            if choice in entry:
                return choice

            else:
                print("Please enter an available number above.")

        except ValueError:
            print("Please enter a valid number.")

def record_financial_event(account_data):
    display_options(RECORD_EVENT_OPTIONS)
    choice = get_user_choice(RECORD_EVENT_OPTIONS)
    record_financial_event_handle_choice(choice, account_data)

def manage_accounts(account_data):
    display_options(MANAGE_ACCOUNTS_OPTIONS)
    choice = get_user_choice(MANAGE_ACCOUNTS_OPTIONS)
    manage_accounts_handle_choice(choice, account_data)
# ==================================
# Main Menu Handling Functions
# ==================================

def handle_choice(choice, account_data):

    print(f"You selected: {OPTIONS[choice]}")

    if OPTIONS[choice] == "Record Financial Event":
        record_financial_event(account_data)
        
    if OPTIONS[choice] == "View Portfolio":
        pass

    if OPTIONS[choice] == "View Cash Flow":
        pass

    if OPTIONS[choice] == "Refresh Market Data":
        pass

    if OPTIONS[choice] == "Manage Accounts":
        manage_accounts(account_data)

    if OPTIONS[choice] == "Exit":
        status = "exit"
        return status
        
        
    status = "run"
    return status

# ==================================
# Handle Event Functions
# ==================================

def record_financial_event_handle_choice(choice, account_data):

    print(f"You selected: {RECORD_EVENT_OPTIONS[choice]}")

    if RECORD_EVENT_OPTIONS[choice] == "Deposit":
        info = deposit_event(account_data)
        event_summary(1, info)
        

    if RECORD_EVENT_OPTIONS[choice] == "Withdraw":
        info = withdraw_event(account_data)
        event_summary(2,info)

    if RECORD_EVENT_OPTIONS[choice] == "Buy Stock":
        buy_stock_event()

    if RECORD_EVENT_OPTIONS[choice] == "Sell Stock":
        sell_stock_event()

def manage_accounts_handle_choice(choice, account_data):
    print(f"You selected: {MANAGE_ACCOUNTS_OPTIONS[choice]}")

    if MANAGE_ACCOUNTS_OPTIONS[choice] == "Create Account":
        create_account(account_data)

    if MANAGE_ACCOUNTS_OPTIONS[choice] == "View Accounts":
        pass

    if MANAGE_ACCOUNTS_OPTIONS[choice] == "Delete Account":
        pass

# ==================================
# Event Functions
# ==================================
    # ==============================
    # Record Financial Event
    # ==============================
def deposit_event(account_data):
    date = collect_date()
    dollar_value = collect_dollar_value()
    to_account = collect_to_account(account_data)

    transaction = {"Date":date, 
                    "Dollar Value":dollar_value, 
                    "To Account":to_account}
    return transaction
    
def withdraw_event(account_data):
    date = collect_date()
    dollar_value = collect_dollar_value()
    from_account = collect_from_account(account_data)

    transaction = {"Date":date, 
                     "Dollar Value":dollar_value, 
                     "From Account":from_account,}
    return transaction

def buy_stock_event():
    pass

def sell_stock_event():
    pass

    # ==============================
    # Manage Account
    # ==============================
def create_account(account_data):
    new_account_name = collect_account_name()
    new_account_type = collect_account_type()

    # Build account dictionary

    # Add it to account_data

    # Save account_data

# ==================================
# Data Collection Functions
# ==================================
def collect_date():
    while True:
        try:
            _ = input("Enter a date (YYYY-MM-DD): ")
            date_object = dt.datetime.strptime(_, "%Y-%m-%d").date()
            return str(date_object)
        except ValueError:
            print("Please enter a date in the correct format.")

def collect_dollar_value():
    while True:
        try:
            _ = float(input("What is the dollar value?: "))
            return _
        except ValueError:
            print("Please enter a valid dollar value (e.g. 123.45).")

def collect_to_account(account_data):
    while True:
        account_input = input(
            "What is the name of the account being deposited to? "
        )
        account = find_account_name(account_input, account_data)
        if account:
            return account
        
        print("The account name you entered could not be found. Please try again.")

def collect_from_account(account_data):
    while True:    
        account_input = input("What is the name of the account being withdrawn from?")
            
        account = find_account_name(account_input, account_data)
        if account:
            return account
        
        print("The account name you entered could not be found. Please try again.")

def event_summary(event, transaction):
    print("Transaction Summary\n")
    print(f"Event Type: {RECORD_EVENT_OPTIONS[event]}")
    for _ in transaction:
        print(f"{_}: {transaction[_]}")
    
def collect_account_name():
    new_account_name = input("Please name your account: ")
    return new_account_name

def collect_account_type():
    for _ in ACCOUNT_TYPES_OPTIONS:
        print(f"{_}. {ACCOUNT_TYPES_OPTIONS[_]}")
    new_account_type = input("Which type of account would you like to make?\n")


# ==================================
# Program Setup
# ==================================
def load_accounts():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(base_dir, "data", "accounts.json")
    with open(filepath, "r") as _:
        return json.load(_)


# ==================================
# Data Search
# ==================================
def find_account_name(input_name, account_data):
    for account in account_data:
        if account.lower() == input_name.lower():
            return account
        
    return None

# ==================================
# Run Program
# ==================================

main()