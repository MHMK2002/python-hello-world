import math


class Vector:
    def __init__(self, x, y) -> None:
        self.x = x
        self.y = y

    def __add__(self, other):
        if isinstance(other, Vector):
            x = self.x + other.x
            y = self.y + other.y
            return Vector(x, y)
        return NotImplemented

    def __sub__(self, other):
        if isinstance(other, Vector):
            x = self.x - other.x
            y = self.y - other.y
            return Vector(x, y)
        return NotImplemented

    def __mul__(self, other):
        if isinstance(other, (float, int)):
            x = self.x * other
            y = self.y * other
            return Vector(x, y)
        return NotImplemented

    def __truediv__(self, other):
        if isinstance(other, (float, int)):
            x = self.x / other
            y = self.y / other
            return Vector(x, y)
        return NotImplemented

    def __bool__(self):
        length = math.sqrt(self.x**2 + self.y**2)
        return length != 0

    def __abs__(self):
        return math.sqrt(self.x**2 + self.y**2)

    def __str__(self) -> str:
        return f'({self.x}, {self.y})'

    def __eq__(self, value: object) -> bool:
        if isinstance(value, Vector):
            return self.x == value.x and self.y == value.y
        return NotImplemented


v1 = Vector(1, 3)
v2 = Vector(2, -3)


x = v1.x + v2.x
y = v1.y + v2.y
v3 = Vector(x, y)
print(v3)

print(v1 + v2)

print(v1 - v2)

print(v1 * 3)

print(v1 / 2)

# print(v2 + 2)  TypeError: unsupported operand type(s) for +: 'Vector' and 'int'


print('-' * 50 + '\n' * 2)

v4 = Vector(0, 0)
if v4:
    print('What the hell!!')
else:
    print('Everything is fine.')


print('-' * 50 + '\n' * 2)
v5 = Vector(0, 3)
v6 = Vector(0, 3)
print(v5 == v6)

print('-' * 50 + '\n' * 2)
print(abs(v1))
