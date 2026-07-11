# ==================================
# Imports
# ==================================

import datetime as dt

# ==================================
# Menu Options
# ==================================

OPTIONS = {
    1: "Record Financial Event",
    2: "View Portfolio",
    3: "View Cash Flow",
    4: "Refresh Market Data",
    5: "Exit"
}

RECORD_EVENT_OPTIONS = {
    1: "Deposit",
    2: "Withdraw",
    3: "Buy Stock",
    4: "Sell Stock",
}

status = "run"

# ==================================
# Saved Accounts
# ==================================

account_names = ["checking"]

# ==================================
# Main Program
# ==================================

def main():
    print(
        "==================================\n"
        "    Financial Operating System    \n"
        "==================================\n\n"
    )

    
    while True:
        display_options(OPTIONS)
        choice = get_user_choice(OPTIONS)
        status = handle_choice(choice)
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

def record_financial_event():
    display_options(RECORD_EVENT_OPTIONS)
    choice = get_user_choice(RECORD_EVENT_OPTIONS)
    record_financial_event_handle_choice(choice)

# ==================================
# Main Menu Handling Functions
# ==================================

def handle_choice(choice):

    print(f"You selected: {OPTIONS[choice]}")

    if choice == 1:
        record_financial_event()
        
    if choice == 2:
        pass

    if choice == 3:
        pass

    if choice == 4:
        pass

    if choice == 5:
        status = "exit"
        return status
        
        
    status = "run"
    return status

# ==================================
# Record Event Functions
# ==================================

def record_financial_event_handle_choice(choice):

    print(f"You selected: {RECORD_EVENT_OPTIONS[choice]}")

    if choice == 1:
        info = deposit_event()
        event_summary(1, info)
        

    if choice == 2:
        info = withdraw_event()
        event_summary(2,info)

    if choice == 3:
        buy_stock_event()

    if choice == 4:
        sell_stock_event()

# ==================================
# Event Functions
# ==================================

def deposit_event():
    date = collect_date()
    dollar_value = collect_dollar_value()
    to_account = collect_to_account()

    transaction = {"Date":date, 
                    "Dollar Value":dollar_value, 
                    "To Account":to_account}
    return transaction
    
def withdraw_event():
    date = collect_date()
    dollar_value = collect_dollar_value()
    from_account = collect_from_account()
    to_account = collect_to_account()

    transaction = {"Date":date, 
                     "Dollar Value":dollar_value, 
                     "From Account":from_account,
                     "To Account":to_account}
    return transaction

def buy_stock_event():
    pass

def sell_stock_event():
    pass
# ==================================
# Data Collection Functions
# ==================================
def collect_date():
    while True:
        try:
            _ = input("Enter a date (YYYY-MM-DD): ")
            date_object = dt.datetime.strptime(_, "%Y-%m-%d").date()
            return date_object
        except ValueError:
            print("Please enter a date in the correct format.")

def collect_dollar_value():
    while True:
        try:
            _ = float(input("What is the dollar value?: "))
            return _
        except ValueError:
            print("Please enter a valid dollar value (e.g. 123.45).")

def collect_to_account():
    while True:
        try:    
            _ = str(input("What is the name of the account being deposited to?"))
            if _ in account_names:
                return _
            else:
                print("The account name you entered could not be found. Please try again.")
        except ValueError:
            print("Please enter a valid account name.")

def collect_from_account():
    while True:
        try:    
            _ = str(input("What is the name of the account being withdrawn from?"))
            if _ in account_names:
                return _
            else:
                print("The account name you entered could not be found. Please try again.")
        except ValueError:
            print("Please enter a valid account name.")

def event_summary(event, transaction):
    print("Transaction Summary\n")
    print(f"Event Type: {RECORD_EVENT_OPTIONS[event]}")
    for _ in transaction:
        print(f"{_}: {transaction[_]}")
    

# ==================================
# Run Program
# ==================================

main()