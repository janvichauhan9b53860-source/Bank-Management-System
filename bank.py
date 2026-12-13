
class Bank:

    def __init__(self):
        self.accounts = {}

    # Create account
    def create_account(self, account):

        self.accounts[account.account_number] = account
        print("Account created successfully!")

    # Find account
    def get_account(self, account_number):

        if account_number not in self.accounts:
            raise ValueError("Account not found")

        return self.accounts[account_number]

    # Transfer money
    def transfer(self, sender_number, receiver_number, amount):

        sender = self.get_account(sender_number)
        receiver = self.get_account(receiver_number)

        sender.withdraw(amount)
        receiver.deposite(amount)

        print("Money transferred successfully!")


