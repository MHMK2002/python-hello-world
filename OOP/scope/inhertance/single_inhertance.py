class Animal:
    def __init__(self, age: int) -> None:
        self.age = age

    def speak(self):
        print('Animal is speaking...')

    def get_info(self):
        print(f'Animal is {self.age} years old')


class Dog(Animal):

    def __init__(self, age, color, species):
        super().__init__(age)
        self.color = color
        self.species = species

    def speak(self):
        print('Dog is speaking...')


d1 = Dog(10, 'black', 'zherman')
d1.get_info()
