class Location:
    def __init__(self, name: str, description: str, options={}, items={}, change_options={}, change_items={}):
        self.name = name
        self.description = description
        self.options = options
        self.items = items
        self.change_options = change_options
        self.change_items = change_items

    def add_option(self, input, destination):
        self.options[input] = [destination]
    def add_item(self, item_name, description):
        self.items[item_name] = [description]

class Player:
    def __init__(self, name: str, health: int):
        self.name = name
        self.health = health
        self.inventory = {}

    def pickup_item(self, item_name, item_description):
        self.inventory[item_name] = [item_description]

l0 = Location("Hallway", "You stand in a long hallway.", {"Walk forwards": 1}, {"key":"on the floor."}, {"Pick up key": 1})
l1 = Location("Room", "You stand in a small room", {"Walk backwards": 0}, {})

locations_visited = {}

locations = {0:l0, 1:l1}
current_location_id = 0
current_location = l0

def parse_options(change_options: dict, change_items: dict):
    global locations_visited
    global locations
    global current_location_id
    global current_location

    if change_options != {}:
        for key, value in list(change_options.items()):
            current_location.add_option(key, value)

    if change_items != {}:
        for key, value in change_items.items():
            current_location.add_item(key, value)

def change_location(choice):
    global locations_visited
    global locations
    global current_location_id
    global current_location

    current_location_id = list(locations[current_location_id].options.values())[choice]
    current_location = locations[current_location_id]

    parse_options(current_location.change_options, current_location.change_items)

playing = 1

while playing:
    if current_location_id != None:
        try:
            locations_visited[current_location_id] += 1
        except:
            locations_visited.update({current_location_id: 1})

        print(locations[current_location_id].description)
        for key, value in (locations[current_location_id].items).items():
            print(f"You see a {key} {value}")

        i = 1
        print("You can:")
        for key, value in (locations[current_location_id].options).items():
            print(f"{i}. {key}")
            i += 1

        choice = -1

        while choice < 1 or choice > len(locations[current_location_id].options.items()):
            try:
                choice = int(input("> "))
            except KeyboardInterrupt:
                print("Exiting...")
                quit()
            except:
                print("Enter a number corresponding to a choice.")


        choice -= 1
        change_location(choice)
