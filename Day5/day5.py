import re
import itertools

with open("day5_input.txt", "r") as file:
    string_buttons = file.read().strip().split(" ")

# PART 1
class Button:
    def __init__(self, button):
        self.button = button

        if re.search(r'\[\d+\]', button):
            self.function = lambda val : val + button[1:-1] if val != "0" else button[1:-1]
        elif re.search(r'\[\*\d+\]', button):
            self.function = lambda val : str(int(val) * int(button[2:-1])) 
        elif re.search(r'\[/\d+\]', button):
            self.function = lambda val : str(int(val) // int(button[2:-1])) 
        elif re.search(r'\[\d+->\d+\]', button):
            num1 = button[1:-1].split("->")[0]
            num2 = button[1:-1].split("->")[1]
            self.function = lambda val : val.replace(num1, num2)
        elif re.search(r'oct', button):
            self.function = lambda val : str(oct(int(val)))[2:]
        elif re.search(r'bksp', button):
            self.function = lambda val : val[:-1] if len(val) >= 2 else "0"

    def push(self, val):
        return self.function(val)

def getSum(val, button, limit):
    if button:
        val = button.push(val)

        if limit != -1:
            limit += 1

    if int(val) not in global_vals:
        global_vals.append(int(val))

    if limit >= 3:
        return

    for next_button in buttons:
        getSum(val, next_button, limit)

buttons = []
for button in string_buttons:
    buttons.append(Button(button))

global_vals = []
getSum("0", None, 0)
print(f"PART 1 UNIQUE SUM: {sum(global_vals)}")

# PART 2
# RECURSIVE FUNCTION OF BUTTON PRESSES
# FOR EVERY FUNCTION WHEN PRESSING A BUTTON, ADD TO GLOBAL LIST OF VALS
# FOR EACH BUTTON CAN DO CHECK IF PRESSING BUTTON DOES NOTHING, AND IF NOT, DON'T GO DOWN THAT BRANCH

global_vals = []
getSum("0", None, -1)
print(f"PART 2 UNIQUE SUM: {sum(global_vals)}")

