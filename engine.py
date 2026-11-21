class Location:
    def __init__(self, name: str, description: str, options: dict, items: dict):
        self.name = name
        self.description = description
        self.options = options
        self.items = items

    def add_option(self, input, destination):
        self.options[input] = [destination]

class Player:
    def __init__(self, name: str, health: int):
        self.name = name
        self.health = health
        self.inventory = {}

    def pickup_item(self, item_name, item_description):
        self.inventory[item_name] = [item_description]

l0 = Location("Hallway", "You stand in a long hallway.", {"Walk forwards": 1, "Walk backwards": 2, "Pick up key": 3}, {"key":"on the floor."})

locations = {0:l0}
current_location = 0

playing = 1

while playing:
    if current_location != None:
        print(locations[current_location].description)
        for key, value in (locations[current_location].items).items():
            print(f"You see a {key} {value}")

        i = 1
        for key, value in (locations[current_location].options).items():
            print(f"{i}. {key}")
            i += 1

        choice = -1

        while choice < 1 or choice > len(locations[current_location].options.items()):
            try:
                choice = int(input("> "))
            except:
                print("Enter a number corresponding to a choice.")

    playing = 0