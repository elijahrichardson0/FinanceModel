ACCOUNT_TYPES_OPTIONS = {
    1:"Checking",
    2:"Savings"
}


def create_account(account_data):

    name = collect_account_name()
    account_type = collect_account_type()


    account = {

        "Name": name,
        "Type": account_type,
        "Balance": 0

    }


    account_data.append(account)



def collect_account_name():

    return input("Account name: ")



def collect_account_type():

    for key in ACCOUNT_TYPES_OPTIONS:
        print(
            f"{key}. {ACCOUNT_TYPES_OPTIONS[key]}"
        )


    choice = int(input("Account type: "))

    return ACCOUNT_TYPES_OPTIONS[choice]



def find_account_name(name, account_data):

    for account in account_data:

        if account["Name"].lower() == name.lower():
            return account

    return None