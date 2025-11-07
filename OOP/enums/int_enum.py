from enum import CONTINUOUS, UNIQUE, IntEnum, verify


@verify(UNIQUE, CONTINUOUS)
class Color(IntEnum):
    RED = 0
    GREEN = 1
    BLUE = 2
    WHITE = 3


for color in Color:
    print(f'{color.name}: {color}')
