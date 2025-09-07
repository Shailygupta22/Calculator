from tkinter import *
import math   # √ ke liye

def click(event):
    global sv
    txt = event.widget.cget("text")

    if txt == "=":
        try:
            sv.set(eval(sv.get()))
        except:
            sv.set("Error")

    elif txt == "C":
        sv.set("")

    elif txt == "x²":   # square button
        try:
            val = float(sv.get())
            sv.set(val ** 2)
        except:
            sv.set("Error")

    elif txt == "√":    # square root button
        try:
            val = float(sv.get())
            sv.set(math.sqrt(val))
        except:
            sv.set("Error")

    elif txt == "%":    # percentage button
        try:
            val = float(sv.get())
            sv.set(val / 100)
        except:
            sv.set("Error")

    else:
        sv.set(sv.get() + txt)

def calculator():
    global sv
    w1 = Tk()
    w1.title("Calculator")
    w1.geometry("350x550")
    w1.config(bg="lightblue")

    # Heading
    l1 = Label(w1, text="Calculator", font="lucida 20 bold", bg="lightblue")
    l1.pack(pady=10)

    # Entry box
    sv = StringVar()
    sv.set("")
    e1 = Entry(w1, textvar=sv, font="lucida 18 bold", justify=RIGHT)
    e1.pack(fill=X, ipadx=8, pady=10, padx=10)

    # Buttons layout (using grid)
    btns = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", "00", "=", "+"],
        ["x²", "√", "%", "C"]
    ]

    frame = Frame(w1, bg="lightblue")
    frame.pack()

    for i in range(len(btns)):
        for j in range(len(btns[i])):
            b1 = Button(frame, text=btns[i][j], font="lucida 15 bold",
                        width=5, height=2)  # sab buttons equal size
            b1.grid(row=i, column=j, padx=5, pady=5)
            b1.bind("<Button-1>", click)

    w1.mainloop()

calculator()
