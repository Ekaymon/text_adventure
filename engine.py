class Location:
    def __init__(self, name: str, description: str, x: int, y: int, exits: int, item_names: list, item_locations: list):
        self.name = name
        self.description = description
        self.x = x
        self.y = y
        self.exits = exits
        self.item_names = item_names
        self.item_locations = item_locations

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
        try:
            item_names = fields[5].strip().split("&")
            item_locations = fields[6].strip().split("&")
        except:
            item_names = []
            item_locations = []
        new_location = Location(fields[0], fields[1], int(fields[2]), int(fields[3]), int(fields[4]), item_names, item_locations)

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

    try:
        while playing:
            current_location = player.location

            print(world[current_location].description)

            for i in range(len(world[current_location].item_names)):
                print(f"You see a {world[current_location].item_names[i]} {world[current_location].item_locations[i]}")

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

    except KeyboardInterrupt:
        print("Quitting")
        quit()

main()