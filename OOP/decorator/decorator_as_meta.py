import functools
import random


class DBException(Exception):
    pass


def handle_db_exception(func):
    @functools.wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except DBException:
            return 'Error!'

    return inner


def decorator_as_meta(klass):
    @functools.wraps(klass)
    def inner(*args, **kwargs):
        for key, value in klass.__dict__.items():
            if callable(value):
                setattr(klass, key.lower, handle_db_exception(value))
        return klass(*args, **kwargs)

    return inner


@decorator_as_meta
class DB:
    def find_one(self):
        if random.random() < 0.5:
            raise DBException()
        return {'name': 'Hasan', 'id': 10}

    def find_all(self):
        if random.random() < 0.5:
            raise DBException()
        return [{'name': 'Hasan', 'id': 10}, {'name': 'Hasan', 'id': 10}, {'name': 'Hasan', 'id': 10}]

    def create(self, *args, **kwargs):
        if random.random() < 0.5:
            raise DBException()
        return 'success'


db = DB()
print(db.find_one())
print(db.find_one())
print(db.find_one())
