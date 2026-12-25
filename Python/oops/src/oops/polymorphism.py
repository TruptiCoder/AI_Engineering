from .abstraction import UpiPayment, CardPayment

# Polymorphism means one interface, multiple implementations

payments = [
    UpiPayment(),
    CardPayment()
]

for payment in payments:
    payment.pay(100)
    
# We called exactly the same method but output depends on the actual object that's polymorphism!
