with open("day1_input.txt", "r") as file:
    ids = file.read().split("\n")[:-1]

# PART 1
id_count = {}
for id in ids:
    if id in id_count:
        id_count[id] += 1
    else:
        id_count[id] = 1

sorted_ids = [int(id) for id in list(dict(sorted(id_count.items(), key=lambda item: item[1])).keys())]
print(f"DAY 1 IDS MULTIPLIED: {sorted_ids[-1] * sorted_ids[-2] * sorted_ids[-3]}")

# PART 2
print(f"DAY 2 IDS MULTIPLIED: {sorted_ids[0] * sorted_ids[1] * sorted_ids[2]}")
