class Player:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def losehealth(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0
                
                
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    # Type your deposit method right here!
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount  
        else:
            print("Deposit amount must be positive.")
            
    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")     
               
    def transfer(self, amount, recipient_account):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                recipient_account.deposit(amount)
            else:
                print("Insufficient funds for transfer.")
        else:
            print("Transfer amount must be positive.")
            
                       