from account import Account, SavingsAccount
from bank import Bank

bank = Bank()

while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transfer Money")
    print("6. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":

            number = input("Enter account number: ")
            name = input("Enter holder name: ")

            account = SavingsAccount(number, name)

            bank.create_account(account)

        elif choice == "2":

            number = input("Enter account number: ")
            amount = float(input("Enter amount: "))

            account = bank.get_account(number)
            account.deposite(amount)

        elif choice == "3":

            number = input("Enter account number: ")
            amount = float(input("Enter amount: "))

            account = bank.get_account(number)
            account.withdraw(amount)

        elif choice == "4":

            number = input("Enter account number: ")

            account = bank.get_account(number)

            print("Current Balance:", account.get_balance())

        elif choice == "5":

            sender = input("Sender account: ")
            receiver = input("Receiver account: ")
            amount = float(input("Enter amount: "))

            bank.transfer(sender, receiver, amount)

        elif choice == "6":

            print("Thank you for using our bank!")
            break

        else:
            print("Invalid choice!")

    except ValueError as e:
        print("Error:", e)
