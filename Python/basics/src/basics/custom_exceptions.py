class InsufficientFunds(Exception):
    def __init__(self, balance, amount):
        super().__init__(
            f"Balance ${balance}, needed ${amount}"
        )
        
        self.balance = balance
        self.amount = amount
        
class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFunds(self.balance, amount)
        self.balance -= amount
        print(f"Remaining balance: ${self.balance}")

account = BankAccount(1000)

try:
    account.withdraw(1500)
except InsufficientFunds as e:
    print(f"Transaction failed: {e}")
    
# raise creates and throws an exception
# except catches and handles an exception

# Exception Chaining
cfg = {'root': '/'}
try:
    cfg['port']
except KeyError as e:
    raise RuntimeError("bad config") from e

