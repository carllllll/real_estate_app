# Create a BankAccount class with methods for checking balance, depositing, withdrawing, and showing transaction history. Then create an ATM class that interacts with the BankAccount class to provide a simple command-line interface for users to perform banking operations.
class BankAccount:
    def __init__(self, name, pin, balance=0.0):
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transaction_history = []

    def check_pin(self, entered_pin):
        return self.pin == entered_pin

    def check_balance(self):
        print(f"\nBalance: KES {self.balance:,.2f}\n")

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount.\n")
            return
        self.balance += amount
        self.transaction_history.append(f"Deposited KES {amount:,.2f}")
        print(f"Deposited KES {amount:,.2f}. New balance: KES {self.balance:,.2f}\n")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.\n")
        elif amount > self.balance:
            print("Insufficient funds.\n")
        else:
            self.balance -= amount
            self.transaction_history.append(f"Withdrew KES {amount:,.2f}")
            print(f"Withdrew KES {amount:,.2f}. New balance: KES {self.balance:,.2f}\n")

    def show_history(self):
        if not self.transaction_history:
            print("No transactions yet.\n")
        else:
            print("\nTransaction History:")
            for i, record in enumerate(self.transaction_history, 1):
                print(f"  {i}. {record}")
            print()  # ✅ Outside the loop


class ATM:
    def __init__(self, account):
        self.account = account

    def authenticate(self):
        attempts = 3
        while attempts > 0:
            pin = input("Enter your PIN: ")
            if self.account.check_pin(pin):
                print(f"\nWelcome, {self.account.name}!\n")
                return True
            attempts -= 1
            print(f"Incorrect PIN, {attempts} attempt(s) left.\n")  # ✅ Typo fixed
        print("Card blocked. Too many incorrect attempts.\n")
        return False

    def show_menu(self):
        print("-- ATM Menu --")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Exit")

    def run(self):
        if not self.authenticate():
            return
        while True:
            self.show_menu()
            choice = input("Enter your choice: ")
            if choice == '1':
                self.account.check_balance()
            elif choice == '2':
                try:
                    amount_str = input("Enter amount to deposit: ").replace(",", "").strip()
                    amount = float(amount_str)
                    self.account.deposit(amount)
                except ValueError:
                    print("Invalid input. Please enter a numeric value.\n")
            elif choice == '3':
                try:
                    amount_str = input("Enter amount to withdraw: ").replace(",", "").strip()
                    amount = float(amount_str)
                    self.account.withdraw(amount)
                except ValueError:
                    print("Invalid input. Please enter a numeric value.\n")
            elif choice == '4':
                self.account.show_history()
            elif choice == '5':
                print("Thank you for using the ATM. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    account = BankAccount("Carl Mugo", "2230", 10000.0)
    atm = ATM(account)
    atm.run()