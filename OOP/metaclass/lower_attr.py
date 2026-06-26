from typing import Any


class LowerNamespace(dict):
    def __setitem__(self, key: str, value: Any) -> None:
        return super().__setitem__(key.lower(), value)


class LowerMeta(type):
    @classmethod
    def __prepare__(cls, name, bases, /, **kwds):
        return LowerNamespace()
    

class Student(metaclass=LowerMeta):
    NAME = 'Hasan'
    

print(Student.name)
