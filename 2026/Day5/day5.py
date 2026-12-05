import re
import sys

sys.setrecursionlimit(5000)
with open("day5_input.txt", "r") as file:
    string_buttons = file.read().strip().split(" ")


# PART 1
class Button:
    def __init__(self, button):
        self.button = button

        if re.search(r"\[\d+\]", button):
            self.function = (
                lambda val: val + button[1:-1] if val != "0" else button[1:-1]
            )
            self.type = "append"
        elif re.search(r"\[\*\d+\]", button):
            self.function = lambda val: str(int(val) * int(button[2:-1]))
        elif re.search(r"\[/\d+\]", button):
            self.function = lambda val: str(int(val) // int(button[2:-1]))
        elif re.search(r"\[\d+->\d+\]", button):
            num1 = button[1:-1].split("->")[0]
            num2 = button[1:-1].split("->")[1]
            self.function = lambda val: val.replace(num1, num2)
        elif re.search(r"oct", button):
            self.function = lambda val: str(oct(int(val)))[2:]
        elif re.search(r"bksp", button):
            self.function = lambda val: val[:-1] if len(val) >= 2 else "0"

    def push(self, val):
        return self.function(val)


def getSum(val, button, button_limit):
    sum = 0
    if button:
        val = button.push(val)

        if button_limit != -1:
            button_limit += 1

    if len(val) > 4:
        return sum

    if int(val) not in global_vals:
        global_vals.append(int(val))
        sum += int(val)
    elif button_limit == -1:
        return sum

    for next_button in buttons:
        if button_limit < 3 and not val == next_button.push(val):
            sum += getSum(val, next_button, button_limit)
    return sum


buttons = []
for button in string_buttons:
    buttons.append(Button(button))

global_vals = []
print(f"PART 1 UNIQUE SUM: {getSum('0', None, 0)}")

# PART 2
global_vals = []
print(f"PART 2 UNIQUE SUM: {getSum('0', None, -1)}")
