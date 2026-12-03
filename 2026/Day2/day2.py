with open("day2_input.txt", "r") as file:
    program = file.read().strip()
mappings = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


# PART 1
def calculateDistance(program):
    current_waypoint = "r"
    distance = 0
    for waypoint in program:
        mapped_current, mapped_waypoint = mappings[current_waypoint], mappings[waypoint]
        if mapped_current < mapped_waypoint:
            distance += mapped_waypoint - mapped_current
        else:
            distance += (6 - mapped_current) + mapped_waypoint
        current_waypoint = waypoint
    return distance


print(f"PART 1 TOTAL DISTANCE: {calculateDistance(program)}")

# PART 2
# Optimal setup is to stack rs, then vs, bs, gs, ys, os
r_count, v_count, b_count, g_count, y_count, o_count = (
    program.count("r"),
    program.count("v"),
    program.count("b"),
    program.count("g"),
    program.count("y"),
    program.count("o"),
)
longest_program = f"{'r' * r_count}{'v' * v_count}{'b' * b_count}{'g' * g_count}{'y' * y_count}{'o' * o_count}"
print(f"PART 2 TOTAL DISTANCE: {calculateDistance(longest_program)}")
