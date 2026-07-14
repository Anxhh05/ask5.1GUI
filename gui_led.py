import tkinter as tk
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)

RED = 17
GREEN = 27
BLUE = 22

GPIO.setup(RED, GPIO.OUT)
GPIO.setup(GREEN, GPIO.OUT)
GPIO.setup(BLUE, GPIO.OUT)

def select_led():
    GPIO.output(RED, GPIO.LOW)
    GPIO.output(GREEN, GPIO.LOW)
    GPIO.output(BLUE, GPIO.LOW)

    if led_var.get() == "Red":
        GPIO.output(RED, GPIO.HIGH)

    elif led_var.get() == "Green":
        GPIO.output(GREEN, GPIO.HIGH)

    elif led_var.get() == "Blue":
        GPIO.output(BLUE, GPIO.HIGH)

root = tk.Tk()
root.title("LED Controller")

led_var = tk.StringVar()

tk.Label(root, text="Select LED").pack()

tk.Radiobutton(
    root,
    text="Red",
    variable=led_var,
    value="Red",
    command=select_led
).pack()

tk.Radiobutton(
    root,
    text="Green",
    variable=led_var,
    value="Green",
    command=select_led
).pack()

tk.Radiobutton(
    root,
    text="Blue",
    variable=led_var,
    value="Blue",
    command=select_led
).pack()

tk.Button(
    root,
    text="Exit",
    command=root.destroy
).pack()

root.mainloop()

GPIO.cleanup()
