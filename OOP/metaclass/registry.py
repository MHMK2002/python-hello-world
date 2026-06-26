class Registry(type):
    _handlers = {}

    def __new__(cls, name, bases, namespace):
        res = super().__new__(cls, name, bases, namespace)
        if name != 'BaseHandler':
            cls._handlers[name] = res
        return res

    @classmethod
    def get_handler(cls, name):
        return cls._handlers[name]


class BaseHandler(metaclass=Registry):
    pass


class AudioHandler(BaseHandler): ...


class VideoHandler(BaseHandler): ...


class TextHandler(BaseHandler): ...


print(Registry.get_handler('AudioHandler'))
