import secrets
from dataclasses import dataclass, field

NEXT_ID: int = 0


def gen_id():
    global NEXT_ID
    NEXT_ID += 1
    return NEXT_ID


@dataclass(
    order=True,
    repr=True,
    frozen=True,
    # kw_only=True,
    slots=True,
)
class User:
    first_name: str
    last_name: str
    age: int
    id: int = field(init=False, default_factory=gen_id, compare=False)
    token: str = field(init=False, default_factory=lambda: secrets.token_hex(16), compare=False, repr=False)


u1 = User(first_name='john', last_name='doe', age=43)
setattr(u1, 'password', 123123)
print(u1)
