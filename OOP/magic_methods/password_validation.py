import abc


class BaseValidator(abc.ABC):
    @abc.abstractmethod
    def __call__(self, password) -> bool:
        pass


class MinLengthValidator(BaseValidator):
    def __init__(self, min_length) -> None:
        self.min_length = min_length

    def __call__(self, password) -> bool:
        return len(password) >= self.min_length


class CommonPasswordValidator(BaseValidator):
    def __init__(self, common_passwords) -> None:
        self.common_passwords = common_passwords

    def __call__(self, password) -> bool:
        return password not in self.common_passwords


validators = [MinLengthValidator(8), CommonPasswordValidator(['password', '12345678'])]

# user_pass = getpass('Enter your password: ')
user_pass = input('Enter your password: ')

for validator in validators:
    if not validator(user_pass):
        print(f'Your password is not secure {validator.__class__.__name__}')
        break
else:
    print('Welcome')
