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

class Lock:
    def __init__(self, location: int, requirement: str, change: int):
        self.location = location
        self.requirement = requirement
        self.change = change

class Player:
    def __init__(self, name: str, x: int, y: int, location: int, inventory: list):
        self.name = name
        self.x = x
        self.y = y
        self.location = location
        self.inventory = inventory

world = []
items = []
locks = []

locations_file = "locations.txt"
items_file = "items.txt"
locks_file = "locks.txt"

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

    file = open(locks_file, "r")
    for line in file:
        fields = line.strip().split("~")
        new_lock = Lock(int(fields[0]), fields[1], int(fields[2]))

        locks.append(new_lock)

    return Player("Test", 0, 0, 0, ())

def get_exits(location):
    exits_number = world[location].exits
    exits_list = []

    if int(exits_number / 1) % 2 == 0:
        exits_list.append(1)
    else:
        exits_list.append(0)
    if int(exits_number / 2) % 2 == 0:
        exits_list.append(1)
    else:
        exits_list.append(0)
    if int(exits_number / 4) % 2 == 0:
        exits_list.append(1)
    else:
        exits_list.append(0)
    if int(exits_number / 8) % 2 == 0:
        exits_list.append(1)
    else:
        exits_list.append(0)

    return exits_list

def main():
    player = initialise_game()

    playing = 1

    while playing:
        current_location = player.location

        print(world[current_location].description)
        exits = get_exits(current_location)

        choice = input("> ").strip().lower()

        if choice == "north":
            if exits[0]:
                pass
            else:
                print("You can't go North.")
        elif choice == "east":
            if exits[1]:
                pass
            else:
                print("You can't go East.")
        elif choice == "south":
            if exits[2]:
                pass
            else:
                print("You can't go South.")
        elif choice == "west":
            if exits[3]:
                pass
            else:
                print("You can't go West.")
        else:
            print("Unrecognisded command")

main()