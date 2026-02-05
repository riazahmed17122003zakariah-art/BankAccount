# from Bank import BankAccount,SavingsAccount,CurrentAccount

# name = input("Enter your name: ")

# print("\n1. Savings Account")
# print("\n2. Current Account")


# choice = input("Choose account type: ")
# if choice == "1":
#     account = SavingsAccount(name,0)
# elif choice == "2":
#     account = CurrentAccount(name,0)
# else:
#     print("Invalid choice")
#     exit()

# try:
#     account.load()
#     print("account loaded successfully")
# except:
#     print("No existing account found")

# while True:
#     print("\n1. Deposit")
#     print("\n2. Withdraw")
#     print("\n3. Check Balance")
#     print("\n4. Exit")

#     option = input("Choose an option: ")

#     if option == "1":
#         account.deposit(int(input("Amount: ")))

#     elif option == "2":
#         account.withdraw(int(input("Amount: ")))

#     elif option == "3":
#         account.check_balance( )
        
#     elif option == "4":
#         print("Thank you for using the bank system")
#         break
#     else:
#         print("Invalid choice")
from math_utils import square,cube

Square = square

Cube = cube


print(Square(3))
print(Cube(3))