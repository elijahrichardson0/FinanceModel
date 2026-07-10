# Display system name and possible choices
OPTIONS = {1 : "Record Financial Event",
    2 : "View Portfolio",
    3 : "View Cash Flow",
    4 : "Refresh Market Data",
    5 : "Exit"}
def main():
   display_menu()
   choice = get_user_choice()
   
   print(f"You selected: {OPTIONS[choice]}")
   
def display_menu():
    print(
        "==================================\n"
        "    Financial Operating System    \n"
        "==================================\n\n")
    for n in OPTIONS:
       print(f"{n}. {OPTIONS[n]}")

def get_user_choice():
    # Loop until a valid nubmer is entered
    while True:
        try: 
            choice = int(input("Please choose an option by entering a number above:"))
            return choice

        
        except ValueError:
            print("Please enter a valid number.")
    

    


main()