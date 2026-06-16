from abc import ABC , abstractmethod

class Payment(ABC):
    @abstractmethod
    def Pay(self):
        pass
    @abstractmethod
    def receipt(self):
        pass

class Gpay(Payment):
    def Pay(self):
        print("Payment successfull")
    def receipt(self):
        print("Receipt Generated")

class CreditCard(Payment):
    def Pay(self):
        print("Payment successfull")
    def receipt(self):
        print("Receipt Generated")

g = Gpay()
g.Pay()
g.receipt()
c = CreditCard()
c.Pay()
c.receipt()
