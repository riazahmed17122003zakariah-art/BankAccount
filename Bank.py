class BankAccount:
    def __init__(self,name,balance = 0):
        self.name = name
        self.balance = balance

    def save(self):
            with open("data.txt","w") as file:
                file.write(f"{self.name},{self.balance}")

    def load(self):
        with open("data.txt","r") as file:
            data = file.read().split(",")
            self.name = data[0]
            self.balance = int(data[1])

    def deposit(self,amount):
        self.balance += amount
        print("Deposited:",amount)

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:",amount)
        else:
            print("Insufficient balance")
    
    def check_balance(self):
        print("Current Balance:",self.balance)

class SavingsAccount(BankAccount):
    def add_profit(self):
        self.balance += self.balance * 0.05
        print("Profit added")

    def withdraw(self, amount):
        if self.balance - amount >= 500:
            self.balance -= amount
            print("Withdrawn:",amount)
        else:
            print("Cannot withdraw.Minimum balance of 500 required")

class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        if amount <= self.balance + 5000:
            self.balance -= amount
            print("Withdrawn:",amount)
        else:
            print("Overdraft limit exceeded")