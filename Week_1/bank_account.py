class BankAccount:
    # TODO: Add class attribute here
    bank_name = "python national bank"
    
    # TODO: Add the methods here
    def deposit(self, amount):
        self.balance =+ amount
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance")
    
    def get_balance(self):
        return self.balance
