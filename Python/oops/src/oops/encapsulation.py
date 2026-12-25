# Public - Accessible everywhere
# Protected - Internal-use convention
# Private - Name mangling, not strict privacy

# Python doesn't enforce protected or private access like java does. Name mangling makes accidental access harder, but it isn't a security mechanism

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance # Protected convention
        self.__pin = 1234 # Name-mangled attribute
        
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            
    def get_balance(self):
        return self._balance
    
account = BankAccount("Trupti", 5000)

print(account.owner) # Public
print(account._balance) # Accessible, but protected by convention

#print(account.__pin) # AttributeError

account.deposit(2000)
print(account.get_balance()) # 7000
