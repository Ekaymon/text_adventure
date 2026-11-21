class Location:
    def __init__(self, id: int, name: str, description: str, options: dict, items: list):
        self.id = id
        self.name = name
        self.description = description
        self.options = options
        self.items = items

    def add_option(self, input, destination):
        self.options[input] = [destination]

l1 = Location(0, "Hallway", "You stand in a long hallway.", {"Walk forwards": 1}, ("key"))

