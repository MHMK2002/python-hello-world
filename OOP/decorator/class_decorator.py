from functools import update_wrapper


class Multiple:
    def __init__(self, multi):
        self.multi = multi

    def __call__(self, num):
        return self.multi * num


multi_two = Multiple(2)

print(multi_two(4))


print('\n\n\n' + '-' * 50 + '\n\n\n')


class Logger:
    def __init__(self, func):
        self.func = func
        update_wrapper(self, self.func)

    def __call__(self, *args, **kwargs):
        print(f'`{self.func.__name__}` called with {args}, {kwargs}')
        return self.func(*args, **kwargs)


@Logger
def sum(*nums):
    res = 0
    for num in nums:
        res += num
    return res


print(sum.__name__)
print(sum(1, 2, 3))
