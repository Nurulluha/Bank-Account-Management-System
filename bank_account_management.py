class Account:
    def __init__(self, account_number, initial_balance):
        self.account_number = account_number
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        else:
            print("Invalid deposit amount. Amount must be greater than $0.")
            return False

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount. Amount must be greater than $0.")
            return False
        if amount <= self.balance:
            self.balance -= amount
            return True
        else:
            print("Insufficient balance.")
            return False

    def check_balance(self):
        return self.balance


def create_account(accounts, account_number, initial_balance):
    if not account_number.strip():
        print("Account number cannot be empty.")
        return
    if initial_balance < 0:
        print("Invalid initial balance. Balance cannot be negative.")
        return
    if account_number not in accounts:
        accounts[account_number] = Account(account_number, initial_balance)
        print(f"Account {account_number} created successfully.")
    else:
        print("Account already exists.")


def deposit(accounts, account_number, amount):
    if account_number in accounts:
        if accounts[account_number].deposit(amount):
            print(f"Successfully deposited ${amount:.2f} into account {account_number}.")
    else:
        print("Account does not exist.")


def withdraw(accounts, account_number, amount):
    if account_number in accounts:
        if accounts[account_number].withdraw(amount):
            print(f"Withdrew ${amount:.2f} from account {account_number}.")
    else:
        print("Account does not exist.")


def check_balance(accounts, account_number):
    if account_number in accounts:
        balance = accounts[account_number].check_balance()
        print(f"Account {account_number} balance: ${balance:.2f}.")
    else:
        print("Account does not exist.")


def transfer(accounts, sender_account_number, recipient_account_number, amount):
    if sender_account_number == recipient_account_number:
        print("Cannot transfer funds to the same account.")
        return
    if sender_account_number not in accounts:
        print(f"Sender account {sender_account_number} does not exist.")
        return
    if recipient_account_number not in accounts:
        print(f"Recipient account {recipient_account_number} does not exist.")
        return

    sender_account = accounts[sender_account_number]
    recipient_account = accounts[recipient_account_number]

    if sender_account.withdraw(amount):
        recipient_account.deposit(amount)
        print(f"Transferred ${amount:.2f} from account {sender_account_number} to {recipient_account_number}.")


def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid numeric value.")


def display_menu():
    print("\n--- Bank Account Management System ---")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transfer Money")
    print("6. Exit")


def main():
    accounts = {}
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            account_number = input("Enter account number: ").strip()
            initial_balance = get_float_input("Enter initial balance: ")
            create_account(accounts, account_number, initial_balance)

        elif choice == "2":
            account_number = input("Enter account number: ").strip()
            amount = get_float_input("Enter deposit amount: ")
            deposit(accounts, account_number, amount)

        elif choice == "3":
            account_number = input("Enter account number: ").strip()
            amount = get_float_input("Enter withdrawal amount: ")
            withdraw(accounts, account_number, amount)

        elif choice == "4":
            account_number = input("Enter account number: ").strip()
            check_balance(accounts, account_number)

        elif choice == "5":
            sender_account_number = input("Enter sender account number: ").strip()
            recipient_account_number = input("Enter recipient account number: ").strip()
            amount = get_float_input("Enter transfer amount: ")
            transfer(accounts, sender_account_number, recipient_account_number, amount)

        elif choice == "6":
            print("Exiting Bank Account Management System. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
