from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, acc_no, balance): self._acc_no, self.__balance = acc_no, balance
    def get_balance(self): return self.__balance
    def set_balance(self, amount): self.__balance = amount
    @abstractmethod
    def deposit(self, amount): pass
    @abstractmethod
    def withdraw(self, amount): pass

class SavingsAccount(Account):
    def deposit(self, amt): self.set_balance(self.get_balance() + amt)
    def withdraw(self, amt):
        if self.get_balance() - amt >= 500: self.set_balance(self.get_balance() - amt); print(" Withdrawn")
        else: print(" Min ₹500 required")

class CurrentAccount(Account):
    def deposit(self, amt): self.set_balance(self.get_balance() + amt)
    def withdraw(self, amt):
        if self.get_balance() - amt >= -10000: self.set_balance(self.get_balance() - amt); print("✅ Withdrawn")
        else: print(" Overdraft limit exceeded")

class Customer:
    def __init__(self, name, address, phone): self.name, self.addr, self.phone = name, address, phone

class Bank:
    def __init__(self): self.accounts = {}
    def create_account(self):
        n, a, p = input("Name: "), input("Address: "), input("Phone: ")
        acc, typ, bal = input("Acc No: "), input("Type (savings/current): ").lower(), float(input("Initial Amount: "))
        cust = Customer(n, a, p)
        if typ == 'savings': acc_obj = SavingsAccount(acc, bal)
        elif typ == 'current': acc_obj = CurrentAccount(acc, bal)
        else: print(" Invalid Type"); return
        self.accounts[acc] = (cust, acc_obj)
        print(" Account Created")

    def deposit(self):
        acc, amt = input("Acc No: "), float(input("Amount: "))
        if acc in self.accounts: self.accounts[acc][1].deposit(amt); print("✅ Deposited")
        else: print(" Not Found")

    def withdraw(self):
        acc, amt = input("Acc No: "), float(input("Amount: "))
        if acc in self.accounts: self.accounts[acc][1].withdraw(amt)
        else: print("Not Found")

    def display(self):
        acc = input("Acc No: ")
        if acc in self.accounts:
            c, a = self.accounts[acc]
            print(f"Name: {c.name} | Phone: {c.phone} | Balance: ₹{a.get_balance()}")
        else: print("Not Found")

bank = Bank()
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Display 5.Exit")
    ch = input("Choice: ")
    if ch == '1': bank.create_account()
    elif ch == '2': bank.deposit()
    elif ch == '3': bank.withdraw()
    elif ch == '4': bank.display()
    elif ch == '5': break
    else: print(" Invalid")
