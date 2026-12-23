import re

with open("day4_input.txt", "r") as file:
    barcodes = file.read().strip().split("\n")

# PART 1
# First, get all characters currently in string, cause we will only use those
# Then, trip leading ?s and trailing ?s cause they don't matter I think
# Finally, brute the remaining

def stripBarcode(barcode):
    matches = list(re.finditer(r'[^?]', barcode))
    if not matches:
        return ""

    return barcode[matches[0].start():matches[-1].start()+1]

def getCharList(barcode):
    characters = []
    for c in barcode:
        if c != "?" and c not in characters:
            characters.append(c)
    return characters

def calculateLength(barcode):
    if not barcode:
        return 1

    for i in range(1, len(barcode)+1):
        token = barcode[:i]
        offset = i

        match = True
        while offset < len(barcode):
            next_token = barcode[offset:offset+i]
            if token[:len(next_token)] != next_token:
                match = False
                break

            offset += i

        if match:
            return i

    return -1

def getMinLength(barcode, characters):
    if "?" not in barcode:
        return calculateLength(barcode)

    return min(getMinLength(barcode.replace("?", character, 1), characters) for character in characters)

instructions = 0
for barcode in barcodes:
    stripped_barcode = stripBarcode(barcode)
    characters = getCharList(barcode)
    instructions += getMinLength(stripped_barcode, characters)
print(f"PART 1 TOTAL INSTRUCTIONS: {instructions}")
