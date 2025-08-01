# Virtual ATM System for Teens

# Step 1: Sample user accounts as list of tuples (Name, PIN, Balance)

users = [("Mark", "1234", 6000), ("Junior", "5678", 6000), ("Alyan", "0000", 6000)]

# Step 2: Empty transaction logs (for each user) - use nested lists

transactions = [[] for _ in users]

# Step 3: Login function with while loop
#         Give user specific number of attempts to enter name and pin before quitting.
#         Return the index of user logging in.
def login():
    attempts = 3
    while attempts > 0:
        name = input("Name: ")
        pin = input("enter the PIN: ")
        for i, (n, p, _) in enumerate(users):
            if n == name and p == pin:
                return i
        attempts -= 1
        print(f"Invalid. {attempts} attempts left.")
    return None

# Step 4: ATM Menu (main loop)
# Provide options to check balance, deposit, withdraw, and show mini statement.
def atm_menu(user_index):
    name, _, balance = users[user_index]
    while True:
        print(f"\nWelcome to the elite power ATM {name}!\n1. Balance\n2. Deposit\n3. Withdraw\n4. Mini Statement\n5. Exit")
        choice = input("Choose: ")
        if choice == "1":
            print(f"Balance: ${balance}")
        elif choice == "2":
            amount = int(input("Amount: $"))
            balance += amount
            transactions[user_index].append(f"Deposit: +${amount}")
            print(f"New Balance: ${balance}")
        elif choice == "3":
            amount = int(input("Amount: $"))
            if amount > balance:
                print("Insufficient funds")
            else:
                balance -= amount
                transactions[user_index].append(f"Withdraw: -${amount}")
                print(f"New Balance: ${balance}")
        elif choice == "4":
            print("\nMini Statement:")
            print("\n".join(transactions[user_index][-3:]))  
        elif choice == "5":
            print("Thank you for using the ATM!")
            break

# Step 5: Run program by calling functions in appropriate order

user_index = login()
if user_index is not None:
    atm_menu(user_index)
else:
    print("Login failed. Goodbye!")