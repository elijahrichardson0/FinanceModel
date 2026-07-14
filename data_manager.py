import json
import os


def get_path(filename):
    base_dir = os.path.dirname(
        os.path.abspath(__file__)
    )

    return os.path.join(
        base_dir,
        "data",
        filename
    )

def load_accounts():

    with open(
        get_path("accounts.json"),
        "r"
    ) as file:
        return json.load(file)
    
def save_accounts(account_data):
    with open(
        get_path("accounts.json"),
        "w"
    ) as file:
        
        json.dump(
            account_data,
            file,
            indent=4
        )

def load_transactions():

    with open(
        get_path("transactions.json"),
        "r"
    ) as file:
        return json.load(file)

def save_transactions(transaction_data):

    with open(
        get_path("transactions.json"),
        "w"
    ) as file:

        json.dump(
            transaction_data,
            file,
            indent=4
        ) 