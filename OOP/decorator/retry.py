import functools
from time import sleep


def retry(max_attempt=3, wait_seconds=0.5, handle_exceptions=()):
    def wrapper(func):
        @functools.wraps(func)
        def inner(*args, **kwargs):
            attempt = 0

            while True:
                attempt += 1
                try:
                    return func(*args, **kwargs)
                except handle_exceptions:
                    print(f'Attempt for {attempt} for func {func.__name__}')
                    if attempt == max_attempt:
                        raise
                    else:
                        sleep(wait_seconds)

        return inner

    return wrapper


ATTEMPT = 0


@retry(max_attempt=2, handle_exceptions=(TimeoutError,))
def connect():
    global ATTEMPT
    ATTEMPT += 1
    if ATTEMPT < 2:
        raise TimeoutError()

    return True


class DBTimeoutException(TimeoutError):
    pass


@retry(max_attempt=4, wait_seconds=1, handle_exceptions=(DBTimeoutException,))
def connect_db():
    global ATTEMPT
    ATTEMPT += 1
    if ATTEMPT < 4:
        raise DBTimeoutException()

    return True


print(connect_db())
