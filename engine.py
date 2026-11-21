class Location:
    def __init__(self, name, description, x, y, exits):
        self.name = name
        self.description = description
        self.x = x
        self.y = y
        self.exits = exits

class Item:
    def __init__(self, name, description, location):
        self.name = name
        self.description = description
        self.location = location

class Player:
    def __init__(self, name, location):
        self.name = name
        self.location = location

world = ()
items = ()

def start_game():
    pass