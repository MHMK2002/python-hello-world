from dataclasses import dataclass


@dataclass
class Item:
    name: str
    price: float


class Shipping:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def __iter__(self):
        return iter(self.items)


sh1 = Shipping()
sh1.add_item(Item('Bread', 1.5))
sh1.add_item(Item('Soda', 2.5))
sh1.add_item(Item('French Bread', 3.5))

for item in sh1:
    print(item)
