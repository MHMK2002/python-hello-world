from dataclasses import dataclass, field


@dataclass(
    order=True,
    repr=True,
    # kw_only=True,
    # frozen=True,
)
class User:
    id: int  # TODO: Try to automatic
    first_name: str
    last_name: str
    age: int
    is_admin: bool = False
    favorites: list = field(default_factory=list)


u1 = User(id=1, first_name='john', last_name='doe', age=43)
# u1.age = 21 dataclasses.FrozenInstanceError: cannot assign to field 'age'
u1.favorites.append('Apple')
print(u1)

u2 = User(1, 'john', 'doe', 43)
# print(u1 == u2)

# print(u2 > u1)


print('-' * 50 + '\n' * 2)


def append_and_return(a=[], value=None):
    a.append(value)
    return a


l1 = append_and_return(value=5)
print(l1)

l2 = append_and_return(value=8)
print(l2, l1)
