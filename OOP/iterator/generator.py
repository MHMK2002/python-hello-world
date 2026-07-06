# items = [1, 2, 3, 4, 5, 6]


def gen():
    # while True:
    #     next_item = db.read()
    #     if next_item:
    #         yield i
    #     else:
    #         break
    db = [1, 2, 3, 4, 5, 6]
    for i in db:
        yield i


items = gen()

sum = 0
counter = 0
for item in items:
    sum += item
    counter += 1

avg = sum / counter
print(avg)


def range(start, end, step):
    while start < end:
        yield start
        start += step


for i in range(0, 10, 2):
    print(i)


def tmp():
    yield 1
    return 'return value'


print('-' * 50 + '\n\n')
i = tmp()
print(next(i))

try:
    print(next(i))
except StopIteration as e:
    print(e.value)
