class DocMeta(type):
    def __new__(cls, name, bases, namespace):
        klass = super().__new__(cls, name, bases, namespace)
        if not klass.__doc__ and name != "BaseModel":
            raise TypeError("Doc String is required!")
        return klass


class BaseModel(metaclass=DocMeta): ...


class Student(BaseModel):
    """
    This class responsible of reprising student data
    """


class Teacher(BaseModel):
    pass


print(Student.__doc__)
