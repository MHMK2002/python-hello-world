class Employ:
    def __init__(self, name, salary) -> None:
        self.name = name
        self.__salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, salary):
        if salary <= 0:
            print('Invalid salary')
        elif self.__salary * 1.3 < salary:
            print('To much salary')
        else:
            self.__salary = salary


e1 = Employ('Hassan', 10_000)
print(e1.name)
print(e1.salary)
e1.salary = 18000
print(e1.salary)
