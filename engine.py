class Location:
    def __init__(self, name: str, description: str, options: dict, items: dict, custom_code=""):
        self.name = name
        self.description = description
        self.options = options
        self.items = items
        self.custom_code = custom_code

    def add_option(self, input, destination):
        self.options[input] = [destination]

class Player:
    def __init__(self, name: str, health: int):
        self.name = name
        self.health = health
        self.inventory = {}

    def pickup_item(self, item_name, item_description):
        self.inventory[item_name] = [item_description]

l0 = Location("Hallway", "You stand in a long hallway.", {"Walk forwards": 1}, {"key":"on the floor."})
l1 = Location("Room", "You stand in a small room", {"Walk backwards": 0}, {})

locations = {0:l0, 1:l1}
current_location_id = 0
current_location = l0
next_location_id = 0
next_location = l0

playing = 1

while playing:
    if current_location_id != None:
        print(locations[current_location_id].description)
        for key, value in (locations[current_location_id].items).items():
            print(f"You see a {key} {value}")

        i = 1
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
        current_location_id = list(locations[current_location_id].options.values())[choice]
        current_location = locations[next_location_id]
