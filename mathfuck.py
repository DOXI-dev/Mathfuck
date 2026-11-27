import tkinter as tk
import math

window = tk.Tk()
window.title("Calculator")
window.geometry("189x53")
window.resizable(False, False)

text = tk.Label(window, text="", bg="lightgray", anchor="e")
text.grid(column=0, row=0, columnspan=3, sticky="ew")

stack = []

def handle_button(button):
    if button == "EML" or button == "1":
        text["text"] = button

    if button == "ENTER" and text["text"] in ["1", "EML"]:
        stack.insert(0, text["text"])
        text["text"] = ""

    if len(stack) >= 3 and stack[0] == "EML":
        stack.pop(0)

        try:
            b = float(stack.pop(0))
            a = float(stack.pop(0))

            res = math.exp(a) - math.log(b)
            stack.insert(0, res)
            text["text"] = str(round(res, 6))

        except ValueError:
            text["text"] = "ERROR"

numbers = ["EML", "1", "ENTER"]

for i in range(len(numbers)):
    x = (i // 3) + 1
    y = i % 3

    pressed = numbers[i]

    tk.Button(window, text=pressed, width=3, command=lambda p=pressed: handle_button(p)).grid(row=x, column=y)

window.mainloop()