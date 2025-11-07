class Shape:
    def __init__(self, color) -> None:
        self.color = color

    def info(self):
        print('From Shape class')
        return f"Shape color: {self.color}"


class Rectangle(Shape):
    def __init__(self, color) -> None:
        super().__init__(color)
        self.width = 5
        self.height = 10

    def info(self):
        print('From Rectangle class')
        base_info = super().info()
        return f"{base_info}, Rectangle width: {self.width}, height: {self.height}"


class Diamond(Shape):
    def __init__(self, color) -> None:
        super().__init__(color)
        self.diagonal1 = 6
        self.diagonal2 = 8

    def info(self):
        print('From Diamond class')
        base_info = super().info()
        return f"{base_info}, Diamond diagonal1: {self.diagonal1}, diagonal2: {self.diagonal2}"


class Square(Rectangle, Diamond):

    def info(self):
        print('From Square class')
        base_info = super().info()
        return f"{base_info}, Square side: {self.width}"


sq = Square("Red")
print(sq.info())
print(Square.mro())
