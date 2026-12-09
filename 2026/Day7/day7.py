with open("day7_input.txt", "r") as file:
    flat_locations = file.read().strip().split("\n")

# DAY 1
class Location:
    def __init__(self, location):
        self.id = location.split(" ")[0]
        self.real_location = None
        if "is at" in location:
            self.type = "absolute"
            self.location = location.split("is at ")[1]
        elif "between" in location:
            self.type = "between"
            self.location = location.split("is between ")[1]
        elif "from" in location:
            self.type = "offset"
            self.location = location.split("is ")[1]

    def resolve(self, locations):
        if self.real_location is not None:
            return self.real_location

        if self.type == "absolute":
            self.real_location = [int(location) for location in self.location.split(",")]
            return self.real_location
        elif self.type == "between":
            first_location = locations[self.location.split(" and ")[0]].resolve(locations)
            second_location = locations[self.location.split(" and ")[1]].resolve(locations)
            self.real_location = [(first_location[0] + second_location[0])//2, (first_location[1] + second_location[1])//2]
            return self.real_location
        elif self.type == "offset":
            offset_values = self.location.split(" from ")[0].split(",")
            offset_location = locations[self.location.split(" from ")[1]].resolve(locations)
            self.real_location = [offset_location[0] + int(offset_values[0][1:]) * (1 if offset_values[0][0] == "+" else -1), offset_location[1] + int(offset_values[1][1:]) * (1 if offset_values[1][0] == "+" else -1)]
            return self.real_location

locations = {location.split(" ")[0]: Location(location) for location in flat_locations}
shovel_location = [locations[location] for location in locations if location == "SHOVEL"][0].resolve(locations)
print(f"PART 1 SHOVEL LOCATION: {shovel_location[0]},{shovel_location[1]}")
