def __str__(self):
    return f'{self.name}'


# class Student:
#     name = 'Hasan'

#     def __str__(self):
#         return f'{self.name}'


class Person:
    id = 1


Student = type('Student', (Person,), {'name': 'Hasan', '__str__': __str__})

print(Student(), Student().id)
