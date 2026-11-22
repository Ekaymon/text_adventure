class Location:
    def __init__(self, name: str, description: str, x: int, y: int, exits: int, items: dict):
        self.name = name
        self.description = description
        self.x = x
        self.y = y
        self.exits = exits
        self.items = items

class Item:
    def __init__(self, name: str, description: str, location: int):
        self.name = name
        self.description = description
        self.location = location

class Lock:
    def __init__(self, location: int, requirement: str, change: int, new_description: str):
        self.location = location
        self.requirement = requirement
        self.change = change
        self.new_description = new_description

class Player:
    def __init__(self, name: str, x: int, y: int, location: int, inventory: list):
        self.name = name
        self.x = x
        self.y = y
        self.location = location
        self.inventory = inventory

    def collect_item(self, item: Item):
        self.inventory.append(item)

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
            item_descriptions = fields[6].strip().split("&")

            location_items = {}
            for i in range(len(item_names)):
                location_items.update({item_names[i]: item_descriptions[i]})
        except:
            location_items = {}
        new_location = Location(fields[0], fields[1], int(fields[2]), int(fields[3]), int(fields[4]), location_items)

        world.append(new_location)

    file = open(items_file, "r")
    for line in file:
        fields = line.strip().split("~")
        new_item = Item(fields[0], fields[1], int(fields[2]))

        items.append(new_item)

    file = open(locks_file, "r")
    for line in file:
        fields = line.strip().split("~")
        new_lock = Lock(int(fields[0]), fields[1], int(fields[2]), fields[3])

        locks.append(new_lock)

    return Player("Test", 0, 0, 0, [])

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

def collect_item(item_name, location, player: Player):
    for item in items:
        if item.name == item_name and item.location == location:

            try:
                del world[location].items[item_name]
                player.collect_item(item)
                item.location = -1
            except:
                print("Item doesn't exist at location.")
                break

def get_location(x, y):
    for i in range(len(world)):
        if world[i].x == x and world[i].y == y:
            return i

def main():
    player = initialise_game()

    playing = 1

    try:
        while playing:
            player.location = get_location(player.x, player.y)
            current_location = player.location

            player_inventory = []
            for i in range(len(player.inventory)):
                player_inventory.append(player.inventory[i].name)

            for i in range(len(locks)):
                if locks[i].location == current_location:
                    if locks[i].requirement in player_inventory:
                        world[current_location].exits = locks[i].change
                        world[current_location].description = locks[i].new_description

            print(world[current_location].description)

            item_names = list(world[current_location].items.keys())
            item_locations = list(world[current_location].items.values())

            try:
                if item_names[0] != "":
                    for i in range(len(item_names)):
                        print(f"You see a {item_names[i]} {item_locations[i]}")
            except:
                pass

            exits = get_exits(current_location)

            choice = input("> ").strip().lower()

            if choice == "north":
                if exits[0]:
                    player.y += 1
                else:
                    print("You can't go North.")
            elif choice == "east":
                if exits[1]:
                    player.x += 1
                else:
                    print("You can't go East.")
            elif choice == "south":
                if exits[2]:
                    player.y -= 1
                else:
                    print("You can't go South.")
            elif choice == "west":
                if exits[3]:
                    player.x -= 1
                else:
                    print("You can't go West.")
            elif choice == "check inventory":
                for i in range(len(player.inventory)):
                    print(f"{player.inventory[i].name} - {player.inventory[i].description}")
            else:
                command = choice.strip().split(" ")
                if command[0] == "pick":
                    if command[2] in (item_names):
                        collect_item(command[2], current_location, player)
                    else:
                        print(f"There is no {command[2]} here.")
                else:
                    print("Unrecognised command.")

            print("")

    except KeyboardInterrupt:
        print("Quitting")
        quit()

if __name__ == "__main__":
    main()