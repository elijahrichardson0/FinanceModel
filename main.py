from accounts import *
from transactions import *
from data_manager import *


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
    4: "Sell Stock"
}


MANAGE_ACCOUNTS_OPTIONS = {
    1: "Create Account",
    2: "View Accounts",
    3: "Delete Account"
}


def display_options(options):
    for key in options:
        print(f"{key}. {options[key]}")


def get_user_choice(options):

    while True:
        try:
            choice = int(input("Choose an option: "))

            if choice in options:
                return choice

            print("Invalid option.")

        except ValueError:
            print("Enter a number.")


def record_financial_event(account_data, transaction_data):

    display_options(RECORD_EVENT_OPTIONS)

    choice = get_user_choice(RECORD_EVENT_OPTIONS)


    if choice == 1:
        transaction = deposit_event(account_data)

    elif choice == 2:
        transaction = withdraw_event(account_data)

    elif choice == 3:
        transaction = buy_stock_event(account_data)

    elif choice == 4:
        transaction = sell_stock_event(account_data)


    transaction_data.append(transaction)

    save_transactions(transaction_data)

    event_summary(choice, transaction)



def manage_accounts(account_data):

    display_options(MANAGE_ACCOUNTS_OPTIONS)

    choice = get_user_choice(MANAGE_ACCOUNTS_OPTIONS)


    if choice == 1:
        create_account(account_data)
        save_accounts(account_data)



def handle_choice(choice, account_data, transaction_data):

    if choice == 1:
        record_financial_event(account_data, transaction_data)

    elif choice == 5:
        manage_accounts(account_data)

    elif choice == 6:
        return "exit"

    return "run"



def main():

    account_data = load_accounts()
    transaction_data = load_transactions()


    while True:

        print("\nFinancial Operating System\n")

        display_options(OPTIONS)

        choice = get_user_choice(OPTIONS)

        status = handle_choice(
            choice,
            account_data,
            transaction_data
        )


        if status == "exit":
            break



main()