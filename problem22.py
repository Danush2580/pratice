class BankAccount:
    def __init__(self, holder_name, account_number, starting_balance):
        self.holder_name = holder_name
        self.account_number = account_number
        self.balance = starting_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Depositing {amount}...")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawing {amount}...")
        else:
            print("Insufficient funds.")

    def display_balance(self):
        print(f"\nAccount Holder: {self.holder_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance: {self.balance}\n")



account = BankAccount("Abin", 56696949, 200000.0)
account.display_balance()

account.deposit(23390)
account.withdraw(500)

print(f"Final Balance: {account.balance}")
