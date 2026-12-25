from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class UpiPayment(Payment):
    def pay(self, amount):
        print(f"Paid ${amount} using UPI")
        
class CardPayment(Payment):
    def pay(self, amount):
        print(f"Paid ${amount} using credit card")
        
upi = UpiPayment()
card = CardPayment()
#payment = Payment() # TypeError

upi.pay(500)
card.pay(1000)