with open("day6_input.txt", "r") as file:
    mappings = file.read().strip().split("\n")


# SETUP
class Light:
    def __init__(self, id):
        self.id = id
        self.edges = []

    def addEdge(self, light):
        self.edges.append(light)

    def printEdges(self):
        print(f"{self.id}: ", end="")
        for edge in self.edges:
            print(f"{edge.id} ", end="")
        print()


lights = {}
for mapping in mappings:
    id = mapping.split("-")[0]
    edge_list = mapping.split("-")[1]

    if id not in lights:
        light = Light(id)
        lights[id] = light
    else:
        light = lights[id]

    edges = edge_list.split(",")
    for edge in edges:
        if edge not in lights:
            new_edge = Light(edge)
            lights[edge] = new_edge
        else:
            new_edge = lights[edge]

        light.addEdge(new_edge)
        new_edge.addEdge(light)

# PART 1
# Start from a corner (a light that has two edges)
starting_light, current_light, last_light = None, None, None
for light in list(lights.values()):
    if len(light.edges) == 2:
        # starting_light is the corner, current_light is one of the next lights on either edge of the corner, and last_light keeps track of the previous visited light (or the corner at the start)
        starting_light = light
        current_light = light.edges[0]
        last_light = light
        break

# Then, follow the grid's edge to the other corner and count (do this by checking edge from corner, getting rid of itself as an option, then checking next light has edge count of 2 or 3 to avoid leaving the edge of the grid)
light_count = 2  # starts at 2 since we've visited two lights: the corner and the next light along the grid's edge
while len(current_light.edges) != 2:
    next_light = [
        light
        for light in current_light.edges
        if light != last_light and len(light.edges) != 4
    ][0]
    last_light = current_light
    current_light = next_light
    light_count += 1

# Once gotten to the other corner along the grid's edge, start from the beginning corner and travel the grid's edge by half the calculated light count to get the middle
current_light = starting_light.edges[0]
last_light = starting_light
middle_count = 2
while middle_count != (light_count // 2) + 1:
    next_light = [
        light
        for light in current_light.edges
        if light != last_light and len(light.edges) != 4
    ][0]
    last_light = current_light
    current_light = next_light
    middle_count += 1

# Then, from that middle light, add itself and its two "non-four edgers" (i.e. the first light going towards the center of the grid) to the "bad list", and move current light to one with four edges
bad_list = [current_light] + [
    light for light in current_light.edges if len(light.edges) < 4
]
current_light = [light for light in current_light.edges if len(light.edges) == 4][0]

# On light with four edges, check all its edge lights and their edges. If they contain an edge or are a light in the "bad list", don't go to that one and add it to a new "bad list" (along with itself)
# Only light without being in the bad list is the next light, as it is traveling away from the grid's edge. Repeat until you've traveled the same half distance calculated before to reach the middle
middle_count = 2
while middle_count != (light_count // 2) + 1:
    new_bad_list = [current_light]
    next_light = None
    for light in current_light.edges:
        if light in bad_list or len(set(light.edges).intersection(set(bad_list))) != 0:
            new_bad_list.append(light)
        else:
            next_light = light
    middle_count += 1
    current_light = next_light
    bad_list = new_bad_list

print(f"PART 1 MIDDLE LIGHT: {current_light.id}")
