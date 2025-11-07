from enum import StrEnum, auto


class Status(StrEnum):
    PENDING = auto()
    COMPLETE = auto()
    FAILED = auto()
    UNKNOWN = auto()

    def is_final(self):
        return self in [Status.COMPLETE, Status.FAILED]


for s in Status:
    print(s)
