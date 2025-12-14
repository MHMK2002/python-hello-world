class Team:
    def __init__(self, name: str, players: list[str]):
        self.name = name
        self.players = players

    def __getitem__(self, key):
        if isinstance(key, int):
            return self.players[key]
        return NotImplemented

    def __setitem__(self, key, value):
        if isinstance(key, int) and isinstance(value, str):
            self.players[key] = value
        return NotImplemented

    def __contains__(self, value):
        if isinstance(value, str):
            return value in self.players
        return NotImplemented

    def __lshift__(self, value):
        if isinstance(value, str):
            self.players.append(value)
            return self
        return NotImplemented

    def __rshift__(self, value):
        if isinstance(value, str):
            if value not in self:
                raise ValueError(f'{value} not found')
            self.players.remove(value)
            return self
        return NotImplemented


t1 = Team('Barcelona', ['Rafinia', 'Yamal'])

print(t1[0], t1[1])

t1[0] = 'Pedri'
print(t1.players)


print('Rafinia' in t1)
print('Pedri' in t1)

t1 << 'Leva' << 'Tereshtegen'
print(t1.players)

t1 >> 'Leva'
print(t1.players)
