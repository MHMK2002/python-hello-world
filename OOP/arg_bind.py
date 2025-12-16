# Positional bind only


def test(a, b, /):
    print(a, b)


test(1, 2)

# TypeError: test() got some positional-only arguments passed as keyword arguments
# test(1, b=2)
# test(a=1, b=2)

print('-' * 50 + '\n' * 2)


# Keyword or Positional
def key_or_post(a, b):
    print(a, b)


key_or_post(1, 2)
key_or_post(1, b=2)
key_or_post(a=1, b=2)
key_or_post(b=2, a=1)


print('-' * 50 + '\n' * 2)


# Keyword
def key_only(*, a, b):
    print(a, b)


# takes 0 positional arguments but 2 were given
# key_only(1, 2)
# key_only(1, b=2)

key_only(a=1, b=2)
key_only(b=2, a=1)


print('-' * 50 + '\n' * 2)

# Keyword with default


def key_with_default_only(*, a, b=5):
    print(a, b)


key_with_default_only(a=3)
key_with_default_only(a=3, b=8)


print('-' * 50 + '\n' * 2)


# args
def simple_args(*args):
    print(args)


simple_args(1, 2, 3, 4)


print('-' * 50 + '\n' * 2)

# TypeError: simple_args() got an unexpected keyword argument 'b'
# simple_args(1, 2, 3, 4, b=4)


def mid_level_args(a, *args):
    print(args)


mid_level_args(1, 2, 3, 4)


print('-' * 50 + '\n' * 2)


# kwargs
def simple_keyword(**kwargs):
    print(kwargs)


simple_keyword(a=1, b=2)

# TypeError: simple_keyword() takes 0 positional arguments but 1 was given
# simple_keyword(3, a=1, b=2)


print('-' * 50 + '\n' * 2)


def mid_level_kwargs(a, **kwargs):
    print(kwargs)


mid_level_kwargs(a=1, b=2)


print('-' * 50 + '\n' * 2)


# Unpack

t1 = (1, 2, 3)
a, b, c = t1
print(a, b, c)


t1 = (1, 2, 3, 4, 5)
a, *b, c = t1
print(a, b, c)


print('-' * 50 + '\n' * 2)

# Function calling


def function_to_call(a, b, c):
    print(f'From function_to_call: {a, b, c}')


args = (1, 2)
function_to_call(*args, 3)


kwargs = {
    'c': 3,
    'b': 2,
    # 'd': 3  # will raise TypeError: function_to_call() got an unexpected keyword argument 'd'
}
function_to_call(1, **kwargs)


print('-' * 50 + '\n' * 2)


# Combined
def combined(*args, **kwargs):
    print(args, kwargs)


combined(1, 2, 3, a=5, c=7)


function_to_call(c=3, *(1, 2))


# Advance
def create_user(id, /, name, *, is_admin, **extra_field):
    print(f'From create_user: {id, name, is_admin, extra_field}')


create_user(1, 'Hasan', is_admin=True, student=True)

print('-' * 50 + '\n' * 2)


# Default value
def func_with_default_value(a=None, b=1, c=123):
    print(a, b, c)


func_with_default_value(1, 2)


print('-' * 50 + '\n' * 2)


def func_with_some_default_value(a=None, *, b):
    print(a, b)


func_with_some_default_value(b=3)
