class Student:
    school = 'AUT'

    def __init__(self, first_name, last_name, age) -> None:
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def print_info(self):
        print(
            f'First name: {self.first_name} - Last name: {self.last_name} - Age: {self.age} - State: {self.get_state(self.age)}'
        )

    @classmethod
    def print_school(cls):
        print(f'School: {cls.school}')

    @staticmethod
    def get_state(age):
        if age < 12:
            return 'Child'
        elif 12 <= age < 18:
            return 'Teen'
        else:
            return 'Adult'


# std1 = Student('John', 'Doe', 17)
# std1.print_info()
# Student.school = 'SUT'
# std1.school = 'TEHRAN'
# std1.print_school()

# std2 = Student('Robert', 'Paterson', 11)
# std2.print_info()
# print(std2.school)
# std1.print_school()


################################################
# print(Student.first_name) AttributeError: type object 'Student' has no attribute 'first_name'
# Student.print_info() TypeError: Student.print_info() missing 1 required positional argument: 'self'
Student.print_school()
print(Student.get_state(11))
