"""
a1 = LinearEquation(a=3, b=5)
a1(3)
a1(5)
"""


class LinearEquation:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __call__(self, x) -> float:
        return self.a * x + self.b


l1 = LinearEquation(a=3, b=5)
print(l1(3))
