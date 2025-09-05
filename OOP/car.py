class Car:

    def __init__(self, compony, model, year) -> None:
        self.compony = compony
        self.model = model
        self.year = year

    def print_info(self):
        print(f'{self.compony}-{self.model} Year:{self.year}')

    def move(self):
        # some work
        print(f'{self.model} moving...')


car1 = Car('benz', 'c200', 2010)
car1.print_info()
car1.move()

print('-' * 100)

car2 = Car('saipa', 'peraid', 2020)
car2.print_info()
