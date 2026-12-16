# Real-Life Example: Payment System
# मान लीजिए हम एक Payment System बना रहे हैं।

# इसमें तीन प्रकार के payment हो सकते हैं:
# - Google Pay
# - Credit Card
# - PayPal
# सभी में payment करने का तरीका अलग-अलग होगा, लेकिन payment करने का एक common method होगा।

from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class GooglePay(Payment):

    def pay(self, amount):
        print(f"Paid Rs.{amount} using Google Pay")


class CreditCard(Payment):

    def pay(self, amount):
        print(f"Paid Rs.{amount} using Credit Card")


class PayPal(Payment):

    def pay(self, amount):
        print(f"Paid Rs.{amount} using PayPal")


p1 = GooglePay()
p2 = CreditCard()
p3 = PayPal()

p1.pay(500)
p2.pay(1000)
p3.pay(1500)