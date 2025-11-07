from enum import STRICT, Flag, IntFlag, auto


class Color(Flag):
    # OR(|), AND(&), XOR(^), INVERT(~)

    RED = 1  # 0001
    GREEN = 2  # 0010
    BLUE = 4  # 0100
    WHITE = 8  # 1000


PURPLE = Color.BLUE | Color.RED
print(f'Red in Purple: {Color.RED in PURPLE}')
print(f'Green in Purple: {Color.GREEN in PURPLE}')


# 5: 101 - 4: 100
# 5 & 4
# 101
# 100
# 100
# 5 | 4
# 101
# 100
# 101


class Permission(IntFlag, boundary=STRICT):
    READ = auto()
    WRITE = auto()
    EXECUTE = auto()
    DELETE = auto()


print((Permission.READ | Permission.WRITE).name)

for p in Permission:
    print(p, p.name)
