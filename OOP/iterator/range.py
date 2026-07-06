class Range:
    def __init__(self, start, end, step) -> None:
        self.start = start
        self.end = end
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.start < self.end:
            res = self.start
            self.start += self.step
            return res
        else:
            raise StopIteration


# for i in Range(0, 10, 2):
#     print(i)


def _for(r1):
    while True:
        try:
            print(next(r1))
        except StopIteration:
            break


r1 = Range(0, 10, 2)
# _for(r1)

# print(next(r1))
# print(next(r1))
# print(next(r1))
# print(next(r1))
# print(next(r1))
# print(next(r1))  # raise StopIteration


arr = [0, 2, 4, 6, 8]

# print(next(arr)) # TypeError: 'list' object is not an iterator

arr_iterator = iter(arr)
print(next(arr_iterator))
print(next(arr_iterator))
print(next(arr_iterator))
