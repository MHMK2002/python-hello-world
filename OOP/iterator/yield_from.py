items = [1, 2, 3, 4]


def items_generator():
    yield from items


gen = items_generator()
print(next(gen))
print(next(gen))
print(next(gen))


print('-' * 50 + '\n\n')


def tehran_server_logs():
    yield "TEH - 200 OK"
    yield "TEH - 500 Internal Error"


def shiraz_server_logs():
    yield "SHZ - 200 OK"
    yield "SHZ - 500 Database down"


def central_monitoring_system():
    yield from tehran_server_logs()
    yield from shiraz_server_logs()


for log in central_monitoring_system():
    print(log)
