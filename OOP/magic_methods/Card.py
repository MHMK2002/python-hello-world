from datetime import datetime


class Card:
    def __init__(self, type, count) -> None:
        self.type = type
        self.count = count

    def __str__(self) -> str:
        return f'{self.count} {self.type}'

    def __repr__(self) -> str:
        return f'Card({self.type}, {self.count})'


card1 = Card('Khaj', 12)

print(str(card1))  # 12 Khaj
print(repr(card1))


print('-' * 50 + '\n' * 2)


hello_world = 'Hello\nWorld'
print(hello_world)
print(repr(hello_world))

print('-' * 50 + '\n' * 2)


d1 = datetime.now()

print(d1)
print(repr(d1))
