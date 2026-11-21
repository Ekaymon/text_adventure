class Location:
    def __init__(self, name: str, description: str, x: int, y: int, exits: int):
        self.name = name
        self.description = description
        self.x = x
        self.y = y
        self.exits = exits

class Item:
    def __init__(self, name: str, description: str, location: int):
        self.name = name
        self.description = description
        self.location = location

class Player:
    def __init__(self, name: str, x: int, y: int):
        self.name = name
        self.x = x
        self.y = y

world = []
items = []

locations_file = "locations.txt"
items_file = "items.txt"

def initialise_game():
    file = open(locations_file, "r")
    for line in file:
        fields = line.strip().split("~")
        new_location = Location(fields[0], fields[1], int(fields[2]), int(fields[3]), int(fields[4]))

        world.append(new_location)

    file = open(items_file, "r")
    for line in file:
        fields = line.strip().split("~")
        new_item = Item(fields[0], fields[1], int(fields[2]))

        items.append(new_item)

initialise_game()