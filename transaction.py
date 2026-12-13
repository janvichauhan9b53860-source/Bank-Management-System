

class Transaction:
    def __init__(self):
        self.history = []

    def add_transaction(self,message):
        self.history.append(message)

    def show_history(self):
        print("/n Transaction history:")

        for item in self.history:
            print(item)

