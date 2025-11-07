from enum import KEEP, Flag, auto


class Permission(Flag, boundary=KEEP):
    READ = auto()
    WRITE = auto()
    EXECUTE = auto()
    DELETE = auto()


p1 = Permission(20)
print(p1)
