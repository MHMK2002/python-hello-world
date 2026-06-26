class Meta(type):
    def __new__(cls, name, bases, namespace):
        print("Hello from meta")
        return super().__new__(cls, name, bases, namespace)


class A(metaclass=Meta):
    def __init__(self):
        print("Hello from init")


a = A()
print(a)
print(type(a))
print(A is int)
