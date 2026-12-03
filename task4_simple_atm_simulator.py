# Demonstration credentials and starting balance
CORRECT_PIN = "1234"
MAX_PIN_ATTEMPTS = 3


def login():
    for attempt in range(MAX_PIN_ATTEMPTS):
        entered_pin = input("Enter your 4-digit PIN: ")

        if entered_pin == CORRECT_PIN:
            print("\nLogin successful!")
            return True

        remaining = MAX_PIN_ATTEMPTS - attempt - 1
        if remaining:
            print(f"Incorrect PIN. Attempts remaining: {remaining}")

    print("Too many incorrect attempts. Access denied.")
    return False


def check_balance(balance):
    print(f"Available Balance: Rs. {balance:.2f}")


def deposit(balance):
    try:
        amount = float(input("Enter deposit amount: Rs. "))

        if amount <= 0:
            print("Deposit amount must be greater than zero.")
        else:
            balance += amount
            print("Deposit successful.")
            check_balance(balance)

    except ValueError:
        print("Invalid amount. Please enter a number.")

    return balance


def withdraw(balance):
    try:
        amount = float(input("Enter withdrawal amount: Rs. "))

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > balance:
            print("Insufficient balance.")
        else:
            balance -= amount
            print("Withdrawal successful.")
            check_balance(balance)

    except ValueError:
        print("Invalid amount. Please enter a number.")

    return balance


def atm_menu(balance):
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            balance = deposit(balance)
        elif choice == "3":
            balance = withdraw(balance)
        elif choice == "4":
            print("Thank you for using the ATM Simulator.")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


def main():
    print("===== SIMPLE ATM SIMULATOR =====")
    balance = 5000.00

    if login():
        atm_menu(balance)


if __name__ == "__main__":
    main()
