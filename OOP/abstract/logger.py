from abc import ABC, abstractmethod


class BaseLogger(ABC):
    def log(self, msg):
        print("LOG:", msg)

    @abstractmethod
    def save(self, msg):
        self.log(msg)


class FileLogger(BaseLogger):
    def __init__(self, filename):
        self.filename = filename

    def save(self, msg):
        super().log(msg)
        with open(self.filename, 'a', encoding='utf-8') as f:
            f.write(msg + '\n')


f1 = FileLogger('app.log')
f1.save('This is a log message.')
