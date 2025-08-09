import tkinter as tk
from tkinter import messagebox
from abc import ABC, abstractmethod

# --- Account Classes ---

class Account(ABC):
    def __init__(self, acc_no, balance):
        self._acc_no = acc_no
        self.__balance = balance

    def get_balance(self): return self.__balance
    def set_balance(self, amount): self.__balance = amount

    @abstractmethod
    def deposit(self, amount): pass

    @abstractmethod
    def withdraw(self, amount): pass

class SavingsAccount(Account):
    def deposit(self, amt): self.set_balance(self.get_balance() + amt)
    def withdraw(self, amt):
        if self.get_balance() - amt >= 500:
            self.set_balance(self.get_balance() - amt)
            return " Withdrawn"
        return " Minimum ₹500 balance required"

class CurrentAccount(Account):
    def deposit(self, amt): self.set_balance(self.get_balance() + amt)
    def withdraw(self, amt):
        if self.get_balance() - amt >= -10000:
            self.set_balance(self.get_balance() - amt)
            return " Withdrawn"
        return " Overdraft limit exceeded"

class Customer:
    def __init__(self, name, address, phone):
        self.name, self.address, self.phone = name, address, phone

# --- Bank Class ---

class Bank:
    def __init__(self): self.accounts = {}

    def create_account(self, name, addr, phone, acc_no, acc_type, bal):
        customer = Customer(name, addr, phone)
        if acc_type == "savings":
            account = SavingsAccount(acc_no, bal)
        elif acc_type == "current":
            account = CurrentAccount(acc_no, bal)
        else:
            return " Invalid account type"
        self.accounts[acc_no] = (customer, account)
        return " Account Created"

    def deposit(self, acc_no, amount):
        if acc_no in self.accounts:
            self.accounts[acc_no][1].deposit(amount)
            return " Deposited"
        return " Account not found"

    def withdraw(self, acc_no, amount):
        if acc_no in self.accounts:
            return self.accounts[acc_no][1].withdraw(amount)
        return " Account not found"

    def display(self, acc_no):
        if acc_no in self.accounts:
            cust, acc = self.accounts[acc_no]
            return f"Name: {cust.name}\nPhone: {cust.phone}\nBalance: ₹{acc.get_balance()}"
        return " Account not found"

# --- GUI App ---

class BankApp:
    def __init__(self, root):
        self.bank = Bank()
        self.root = root
        self.root.title("ABC Bank Management System")
        self.root.geometry("400x400")
        self.main_menu()

    def clear_frame(self):
        for widget in self.root.winfo_children(): widget.destroy()

    def main_menu(self):
        self.clear_frame()
        tk.Label(self.root, text="ABC BANK", font=("Arial", 20)).pack(pady=10)
        tk.Button(self.root, text="Create Account", width=25, command=self.create_account_ui).pack(pady=5)
        tk.Button(self.root, text="Deposit", width=25, command=self.deposit_ui).pack(pady=5)
        tk.Button(self.root, text="Withdraw", width=25, command=self.withdraw_ui).pack(pady=5)
        tk.Button(self.root, text="View Account", width=25, command=self.display_ui).pack(pady=5)
        tk.Button(self.root, text="Exit", width=25, command=self.root.quit).pack(pady=20)

    def create_account_ui(self):
        self.clear_frame()
        tk.Label(self.root, text="Create Account", font=("Arial", 16)).pack()
        entries = {}
        for field in ["Name", "Address", "Phone", "Acc No", "Initial Amount"]:
            tk.Label(self.root, text=field).pack()
            entries[field] = tk.Entry(self.root)
            entries[field].pack()

        acc_type = tk.StringVar()
        tk.Radiobutton(self.root, text="Savings", variable=acc_type, value="savings").pack()
        tk.Radiobutton(self.root, text="Current", variable=acc_type, value="current").pack()

        def submit():
            result = self.bank.create_account(
                entries["Name"].get(), entries["Address"].get(), entries["Phone"].get(),
                entries["Acc No"].get(), acc_type.get(), float(entries["Initial Amount"].get()))
            messagebox.showinfo("Result", result)
            self.main_menu()

        tk.Button(self.root, text="Submit", command=submit).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

    def deposit_ui(self):
        self.clear_frame()
        tk.Label(self.root, text="Deposit", font=("Arial", 16)).pack()
        acc = tk.Entry(self.root); amt = tk.Entry(self.root)
        for lbl, entry in [("Acc No", acc), ("Amount", amt)]:
            tk.Label(self.root, text=lbl).pack(); entry.pack()

        def submit():
            result = self.bank.deposit(acc.get(), float(amt.get()))
            messagebox.showinfo("Result", result)
            self.main_menu()

        tk.Button(self.root, text="Deposit", command=submit).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

    def withdraw_ui(self):
        self.clear_frame()
        tk.Label(self.root, text="Withdraw", font=("Arial", 16)).pack()
        acc = tk.Entry(self.root); amt = tk.Entry(self.root)
        for lbl, entry in [("Acc No", acc), ("Amount", amt)]:
            tk.Label(self.root, text=lbl).pack(); entry.pack()

        def submit():
            result = self.bank.withdraw(acc.get(), float(amt.get()))
            messagebox.showinfo("Result", result)
            self.main_menu()

        tk.Button(self.root, text="Withdraw", command=submit).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

    def display_ui(self):
        self.clear_frame()
        tk.Label(self.root, text="Account Details", font=("Arial", 16)).pack()
        acc = tk.Entry(self.root)
        tk.Label(self.root, text="Acc No").pack(); acc.pack()

        def submit():
            result = self.bank.display(acc.get())
            messagebox.showinfo("Details", result)
            self.main_menu()

        tk.Button(self.root, text="Show", command=submit).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

# --- Run the App ---

root = tk.Tk()
app = BankApp(root)
root.mainloop()
