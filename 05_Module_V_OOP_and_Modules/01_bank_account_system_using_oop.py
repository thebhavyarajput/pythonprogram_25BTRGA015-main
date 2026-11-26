from abc import ABC, abstractmethod


class AccountInterface(ABC):
    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def get_account_type(self):
        pass


class BankAccount(AccountInterface):
    def __init__(self, account_number, holder_name, initial_balance=0.0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = float(initial_balance)
        self._transactions = [f"Account opened with balance {self.__balance:.2f}"]

    def get_balance(self):
        return self.__balance

    def _set_balance(self, updated_balance):
        self.__balance = float(updated_balance)

    def deposit(self, amount, remark="Standard Deposit"):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._transactions.append(f"Deposited {amount:.2f} ({remark}) | Balance: {self.__balance:.2f}")
        print(f"Deposited {amount:.2f}. Updated Balance: {self.__balance:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount
        self._transactions.append(f"Withdrew {amount:.2f} | Balance: {self.__balance:.2f}")
        print(f"Withdrew {amount:.2f}. Remaining Balance: {self.__balance:.2f}")

    def get_account_type(self):
        return "General Bank Account"

    def display_details(self):
        print(f"\nAccount Number : {self.account_number}")
        print(f"Account Holder : {self.holder_name}")
        print(f"Account Type   : {self.get_account_type()}")
        print(f"Current Balance: {self.__balance:.2f}")
        print("Transactions   :")
        for entry in self._transactions:
            print(f"  - {entry}")

    def __del__(self):
        pass


class SavingsAccount(BankAccount):
    def __init__(self, account_number, holder_name, initial_balance=0.0, interest_rate=4.5):
        super().__init__(account_number, holder_name, initial_balance)
        self.interest_rate = float(interest_rate)

    def get_account_type(self):
        return f"Savings Account ({self.interest_rate}% p.a.)"

    def apply_interest(self):
        interest = round(self.get_balance() * (self.interest_rate / 100.0), 2)
        self.deposit(interest, remark="Annual Interest Credit")
        return interest


class CurrentAccount(BankAccount):
    def __init__(self, account_number, holder_name, initial_balance=0.0, overdraft_limit=10000.0):
        super().__init__(account_number, holder_name, initial_balance)
        self.overdraft_limit = float(overdraft_limit)

    def get_account_type(self):
        return f"Current Account (Overdraft Limit: {self.overdraft_limit:.2f})"

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        available_funds = self.get_balance() + self.overdraft_limit
        if amount > available_funds:
            raise ValueError("Amount exceeds balance plus overdraft limit.")
        updated_balance = self.get_balance() - amount
        self._set_balance(updated_balance)
        self._transactions.append(f"Withdrew {amount:.2f} | Balance: {updated_balance:.2f}")
        print(f"Withdrew {amount:.2f}. Updated Balance: {updated_balance:.2f}")


accounts = {}

while True:
    print("\n--- Bank Account System (OOP) ---")
    print("1. Open Savings Account")
    print("2. Open Current Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Apply Savings Interest")
    print("6. View Account Details")
    print("7. Exit")

    choice = input("Select an option (1-7): ").strip()

    try:
        if choice == "1":
            acc_no = input("Enter Account Number: ").strip().upper()
            if acc_no in accounts:
                raise ValueError("Account number already exists.")
            holder = input("Enter Holder Name: ").strip().title()
            opening = float(input("Enter Opening Balance: "))
            rate = float(input("Enter Interest Rate (%): "))
            accounts[acc_no] = SavingsAccount(acc_no, holder, opening, rate)
            print(f"Savings Account '{acc_no}' created for {holder}.")

        elif choice == "2":
            acc_no = input("Enter Account Number: ").strip().upper()
            if acc_no in accounts:
                raise ValueError("Account number already exists.")
            holder = input("Enter Holder Name: ").strip().title()
            opening = float(input("Enter Opening Balance: "))
            overdraft = float(input("Enter Overdraft Limit: "))
            accounts[acc_no] = CurrentAccount(acc_no, holder, opening, overdraft)
            print(f"Current Account '{acc_no}' created for {holder}.")

        elif choice == "3":
            acc_no = input("Enter Account Number: ").strip().upper()
            account = accounts.get(acc_no)
            if not account:
                raise KeyError("Account not found.")
            amt = float(input("Enter Deposit Amount: "))
            note = input("Enter Remark (blank for default): ").strip()
            if note:
                account.deposit(amt, note)
            else:
                account.deposit(amt)

        elif choice == "4":
            acc_no = input("Enter Account Number: ").strip().upper()
            account = accounts.get(acc_no)
            if not account:
                raise KeyError("Account not found.")
            amt = float(input("Enter Withdrawal Amount: "))
            account.withdraw(amt)

        elif choice == "5":
            acc_no = input("Enter Savings Account Number: ").strip().upper()
            account = accounts.get(acc_no)
            if not account:
                raise KeyError("Account not found.")
            if not isinstance(account, SavingsAccount):
                raise ValueError("Interest applies only to Savings Accounts.")
            account.apply_interest()

        elif choice == "6":
            acc_no = input("Enter Account Number: ").strip().upper()
            account = accounts.get(acc_no)
            if not account:
                raise KeyError("Account not found.")
            account.display_details()

        elif choice == "7":
            print("Exiting Bank Account System.")
            break

        else:
            print("Invalid choice. Select 1 to 7.")

    except (ValueError, KeyError) as err:
        print(f"Transaction Error: {err}")
