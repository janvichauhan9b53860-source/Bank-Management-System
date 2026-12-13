class Account:
    def __init__(self,account_number,holder_name,balance=0):
        self.holder_name = holder_name
        self.account_number = account_number
        self.__balance = balance

    def deposite(self,amount):
        
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.__balance += amount
        print("Money deposited successfully!")

    def withdraw(self,amount):
        if amount <=0:
            raise ValueError("Amount must be positive")
 
        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount
        print("Money withdrawn successfully!")

    
    # Check balance
    def get_balance(self):
        return self.__balance

    # Display account details
    def display(self):
        print("Account Number:", self.account_number)
        print("Holder Name:", self.holder_name)
        print("Balance:", self.__balance)


  



class SavingsAccount(Account):

    def withdraw(self, amount):

        if amount > self.get_balance():
            raise ValueError("Insufficient balance")

        super().withdraw(amount)


class CurrentAccount(Account):

    def withdraw(self, amount):

        if amount > self.get_balance() + 5000:
            raise ValueError("Overdraft limit exceeded")

        if amount <= 0:
            raise ValueError("Amount must be positive")

        # Current account allows overdraft up to 5000
        new_balance = self.get_balance() - amount
        self._Account__balance = new_balance

        print("Withdrawal successful!")
