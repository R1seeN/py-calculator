import tkinter

BUTTON_VALUES = [
    ["AC", "+/-", "%", "+"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "$", "="],
]

RIGHT_SYMBOLS = [
    "/",
    "*",
    "-",
    "+",
    "="
]

TOP_SYMBOLS = ["AC", "+/-", "%"]

ROW_COUNT = len(BUTTON_VALUES)
COLUMN_COUNT = len(BUTTON_VALUES[0])

WHITE = "white"
BLACK = "#1C1C1C"
ORANGE = "#FF9500"
DARK_GRAY = "#505050"
LIGHT_GRAY = "#D4D4D2"

root = tkinter.Tk()
root.title("Calculator")
root.resizable(False, False)

frame = tkinter.Frame(root, bg=DARK_GRAY)
label = tkinter.Label(frame, text="0", font=("Arial", 45), bg=BLACK,
                      fg=WHITE, anchor="e", width=COLUMN_COUNT)
label.grid(row=0, column=0, columnspan=COLUMN_COUNT, sticky="we")

for row in range(ROW_COUNT):
    for column in range(COLUMN_COUNT):
        value = BUTTON_VALUES[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=COLUMN_COUNT-1, height=1,
                                command=lambda x=value: button_clicked(x))

        if value in TOP_SYMBOLS:
            button.config(fg=BLACK, bg=LIGHT_GRAY)

        if value in RIGHT_SYMBOLS:
            button.config(fg=WHITE, bg=ORANGE)

        button.grid(row=row+1, column=column)

frame.pack()

first_value = "0"
operator = None
second_value = None

def clear_all():
    global first_value, operator, second_value
    first_value = None
    operator = None
    second_value = "0"

def button_clicked(value):
    global first_value, operator, second_value, RIGHT_SYMBOLS, TOP_SYMBOLS

    if value in RIGHT_SYMBOLS:
        if value == "=":
            if first_value is not None and operator is not None:
                second_value = label["text"]
                numA = float(first_value)
                numB = float(second_value)

                if operator == "+":
                    label["text"] = numA + numB
                elif operator == "-":
                    label["text"] = numA - numB
                elif operator == "*":
                    label["text"] = numA * numB
                elif operator == "/":
                    label["text"] = numA / numB

                clear_all()

        elif value in "+-*/":
            if operator is None:
                first_value = label["text"]
                label["text"] = "0"
                second_value = "0"

            operator = value

    elif value in TOP_SYMBOLS:
        if value == "AC":
            clear_all()
            label["text"] = "0"
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = str(result)
        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = str(result)
    else:
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value









root.mainloop()
