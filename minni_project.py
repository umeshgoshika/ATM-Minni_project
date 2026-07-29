from abc import ABC, abstractmethod


class Account(ABC):
    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def get_balance(self):
        pass

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass


class SavingAccount(Account):

    def get_balance(self):
        return f"Current Balance: ₹{self.balance}"

    def deposit(self, amount):
        if amount <= 0:
            return "Invalid deposit amount. Please try again."

        elif amount > 1000000:
            return "Deposit failed. Maximum deposit limit is ₹10,00,000."

        else:
            self.balance += amount
            return f"₹{amount} deposited successfully into your Saving Account.\nAvailable Balance: ₹{self.balance}"

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid withdrawal amount. Please try again."

        elif amount > self.balance:
            return f"Insufficient funds . Available Balance: ₹{self.balance}"

        else:
            self.balance -= amount
            return f"₹{amount} withdrawn successfully from your Saving Account.\nAvailable Balance: ₹{self.balance}"


class CurrentAccount(Account):

    def get_balance(self):
        return f"Current Balance: ₹{self.balance}"

    def deposit(self, amount):
        if amount <= 0:
            return "Invalid deposit amount. Please try again."

        elif amount > 10000000:
            return "Deposit failed. Maximum deposit limit is ₹1,00,00,000."

        else:
            self.balance += amount
            return f"₹{amount} deposited successfully into your Current Account.\nAvailable Balance: ₹{self.balance}"

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid withdrawal amount. Please try again."

        elif amount > self.balance:
            return f"Insufficient funds. Available Balance: ₹{self.balance}"

        else:
            self.balance -= amount
            return f"₹{amount} withdrawn successfully from your Current Account.\nAvailable Balance: ₹{self.balance}"


sa = SavingAccount(0)
ca = CurrentAccount(0)


while True:
    print("\n================= WELCOME TO THE ATM SERVICE =================")
    print("1. Saving Account")
    print("2. Current Account")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    # Saving Account
    if choice == 1:

        while True:
            print("\n------ Saving Account ------")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Back")

            option = int(input("Enter your choice: "))

            if option == 1:
                print(sa.get_balance())

            elif option == 2:
                amount = int(input("Enter amount to deposit: "))
                print(sa.deposit(amount))

            elif option == 3:
                amount = int(input("Enter amount to withdraw: "))
                print(sa.withdraw(amount))

            elif option == 4:
                print("Returning to Main Menu...")
                break

            else:
                print("Invalid choice. Please try again.")

    # Current Account
    elif choice == 2:

        while True:
            print("\n------ Current Account ------")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Back")

            option = int(input("Enter your choice: "))

            if option == 1:
                print(ca.get_balance())

            elif option == 2:
                amount = int(input("Enter amount to deposit: "))
                print(ca.deposit(amount))

            elif option == 3:
                amount = int(input("Enter amount to withdraw: "))
                print(ca.withdraw(amount))

            elif option == 4:
                print("Returning to Main Menu...")
                break

            else:
                print("Invalid choice. Please try again.")

    elif choice == 3:
        print("Thank you for using our ATM Service.")
        break

    else:
        print("Invalid choice. Please try again.")