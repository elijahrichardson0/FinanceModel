import datetime as dt


def create_transaction():

    return {

        "Transaction ID": None,
        "Date": None,
        "Type": None,
        "Amount": None,
        "Account": None,
        "Category": None,
        "Ticker": None,
        "Shares": None,
        "Price": None,
        "Description": None

    }



def deposit_event(account_data):

    transaction = create_transaction()

    transaction["Date"] = collect_date()
    transaction["Type"] = "Deposit"
    transaction["Amount"] = collect_dollar_value()
    transaction["Account"] = collect_to_account(account_data)
    transaction["Category"] = "Income"

    return transaction



def withdraw_event(account_data):

    transaction = create_transaction()

    transaction["Date"] = collect_date()
    transaction["Type"] = "Withdrawal"
    transaction["Amount"] = -collect_dollar_value()
    transaction["Account"] = collect_from_account(account_data)
    transaction["Category"] = "Expense"

    return transaction



def buy_stock_event(account_data):

    transaction = create_transaction()

    transaction["Date"] = collect_date()
    transaction["Type"] = "Buy Stock"
    transaction["Amount"] = collect_dollar_value()
    transaction["Account"] = collect_from_account(account_data)
    transaction["Category"] = "Investment"

    transaction["Ticker"] = input("Ticker: ")
    transaction["Shares"] = int(input("Shares: "))
    transaction["Price"] = float(input("Price: "))

    return transaction



def sell_stock_event(account_data):
    pass



def event_summary(event, transaction):

    print("\nTransaction Summary")

    for key in transaction:
        print(f"{key}: {transaction[key]}")



def collect_date():

    while True:

        try:
            value = input("Date YYYY-MM-DD: ")

            date = dt.datetime.strptime(
                value,
                "%Y-%m-%d"
            ).date()

            return str(date)

        except ValueError:
            print("Invalid date")



def collect_dollar_value():

    while True:

        try:
            return float(input("Amount: "))

        except ValueError:
            print("Invalid amount")



def collect_to_account(account_data):

    account = input("Deposit account: ")

    return account



def collect_from_account(account_data):

    account = input("Withdraw account: ")

    return account