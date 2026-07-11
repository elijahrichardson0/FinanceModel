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


# ==================================
# Main Program
# ==================================

def main():
    print(
        "==================================\n"
        "    Financial Operating System    \n"
        "==================================\n\n"
    )

    display_options(OPTIONS)
    choice = get_user_choice(OPTIONS)
    handle_choice(choice)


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


# ==================================
# Main Menu Handling Functions
# ==================================

def handle_choice(choice):

    print(f"You selected: {OPTIONS[choice]}")

    if choice == 1:
        display_options(RECORD_EVENT_OPTIONS)
        get_user_choice(RECORD_EVENT_OPTIONS)
        


# ==================================
# Record Event Functions
# ==================================

def record_event_handle_choice(choice):

    print(f"You selected: {RECORD_EVENT_OPTIONS[choice]}")


# ==================================
# Run Program
# ==================================

main()