import os
import tkinter as tk

basedir = os.path.dirname(__file__)

try:
    from ctypes import windll  # Only exists on Windows.

    myappid = "com.ecosystem-energy.test.test.v1"
    windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
except ImportError:
    pass

window = tk.Tk()
window.title("Hello World")

def handle_button_press(event):
    window.destroy()

button_icon = tk.PhotoImage(
    file=os.path.join(basedir,"icons","icon.png")
 )

button = tk.Button(text="My simple app.",image=button_icon)

button.bind("<Button-1>", handle_button_press)
button.pack()


# Start the event loop.
window.iconbitmap(os.path.join(basedir,"icons","icon.ico"))

window.mainloop()