classdef create_account():
    print("\n Create Account ")
    name = str(input("Enter your name: "))
    pin = int(input("Choose a 4-digit pin: "))
    account = {
        "name": name,
        "pin": pin,
        "balance": 0
    }
    print(f"\nAccount created successfully! Welcome, {name} ")
    return account


def show_balance(account):
    print(f"\nCurrent balance: ${account['balance']}")


def deposit(account):
    print("\n--- Deposit ---")
    amount = int(input("Enter amount to deposit: $"))
    if amount <= 0:
        print("Invalid amount.")
        return
    account["balance"] += amount
    print(f"Deposit successful! New balance: ${account['balance']}")


def withdraw(account):
    print("\n--- Withdraw ---")
    for attempts in range(3):
        entered_pin = int(input("Enter your pin: "))
        if entered_pin == account["pin"]:
            amount = int(input("Enter amount to withdraw: $"))
            if amount > account["balance"]:
                print("Insufficient funds.")
            else:
                account["balance"] -= amount
                print(f"Withdrawal successful! New balance: ${account['balance']}")
            break
        else:
            print(f"Wrong pin. {2 - attempts} attempts remaining.")
    else:
        print("Account disabled. Too many failed attempts.")


def show_menu():
    print("\n--- Main Menu ---")
    print("1. Show Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")


if __name__ == "__main__":
    account = create_account()

    while True:
        show_menu()
        choice = input("\nChoose an option (1-4): ")

        if choice == "1":
            show_balance(account)
        elif choice == "2":
            deposit(account)
        elif choice == "3":
            withdraw(account)
        elif choice == "4":
            print(f"\nGoodbye, {account['name']}! ")
            break
        else:
            print("Invalid option. Try again.")