class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."

    def talk(self):
        return "I love programming."


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        base_introduction = super().introduce()
        return f"{base_introduction} I teach {self.subject}."

    # Overridden method is not necessary
    # def talk(self, topic):
        # return f"I love teaching {topic}."


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def introduce(self):
        base_introduction = super().introduce()
        return f"{base_introduction} I am in grade {self.grade}."


t1 = Teacher("Alice", 30, "Mathematics")
s1 = Student("Bob", 20, "Bachelor")

print(t1.introduce())
print(s1.introduce())
