# Class attributes - shared by all instances and defined inside class
# Instance attributes - Belongs to individual object and usually defined using self

class BankAccount:
    bank_name = "SBI" # class attribute
    
    def __init__(self, owner, balance):
        self.owner = owner # Instance attribute
        self.balance = balance # Instance attribute
        
account1 = BankAccount("Trupti", 10000)
account2 = BankAccount("Shweta", 5000)

print(account1.bank_name)
print(account2.bank_name)

print(account1.balance)
print(account2.balance)

BankAccount.bank_name = "HDFC"
print(account1.bank_name)
print(account2.bank_name)
