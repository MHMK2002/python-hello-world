from abc import ABC, abstractmethod


class PaymentGateway(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

    @classmethod
    @abstractmethod
    def validate_amount(cls, amount):
        pass

    @property
    @abstractmethod
    def name(self):
        pass

    @name.setter
    @abstractmethod
    def name(self, value):
        pass


class PaypalGateway(PaymentGateway):

    def __init__(self, name) -> None:
        self._name = name

    def pay(self, amount):
        print(f'{amount} is payed')

    @classmethod
    def validate_amount(cls, amount):
        return amount >= 1000

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value


paypal = PaypalGateway('My Paypal')
paypal.pay(1500)
print(paypal.validate_amount(1500))
print(paypal.name)
paypal.name = 'New Paypal Name'
print(paypal.name)
