import functools
import time


def logger(func):
    @functools.wraps(func)
    def inner(*args, **kwargs):
        print(f'`{func.__name__}` called with {args}, {kwargs}')
        return func(*args, **kwargs)

    return inner


def monitoring(func):
    @functools.wraps(func)

    def inner(*args, **kwargs):
        start = time.perf_counter()
        res = func(*args, **kwargs)
        print(f'{(time.perf_counter() - start) * 10 ** 6 :.2f} us for function {func.__name__}')
        return res

    # inner.__name__ = func.__name__
    # inner.__module__ = func.__module__
    # inner.__doc__ = func.__doc__

    return inner


@monitoring
# @logger
def pow(a, b):
    """
    Power function ...
    """

    return a**b


def pow2(a, b):
    return a**b


# pow22 = logger(monitoring(pow2))

# print(pow22(2, 3))
print(pow(2, 3))
print(pow.__name__)
print(pow.__doc__)


@logger
def negative(a):
    return -a


@logger
def sum(*nums):
    res = 0
    for num in nums:
        res += num
    return res


@logger
def do_nothing():
    return None


# print(pow(2, 3))
# print(negative(1))
# print(sum(1, 3, 4))
# print(do_nothing())
