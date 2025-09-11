from pprint import pprint

_BankAccount__test = 'You think this is not exists?'


class BankAccount:
    def __init__(self, owner, balance) -> None:
        self.owner = owner
        self._balance = balance
        self.__password = "1234"

    def __check_password(self, password):
        return self.__password == password

    def _check_withdraw_possible(self, amount):
        return self._balance >= amount

    def get_balance(self):
        print(f'Your balance is {self._balance}')

    def withdraw(self, amount, password):
        if not self.__check_password(password):
            print('Password or username are invalid.')
        elif not self._check_withdraw_possible(amount):
            print('You have\'nt enough money')
        else:
            self._balance -= amount
            print('OK')

    def print_test(self):
        # __test => _BankAccount__test
        print(__test)

    def print_locals(self):
        pprint(dir(self))


account = BankAccount('Hassan', 10_000)
account.get_balance()
account.withdraw(5000, '1234')
account.get_balance()
print('-' * 50)
print(account._check_withdraw_possible(5000))
# print(account.__check_password("1234")) AttributeError: 'BankAccount' object has no attribute '__check_password'

# You think also this raise an AttributeError?
print(account._BankAccount__password)

account.print_test()


print('-' * 50)
print('\n\n\n')

account.print_locals()
