## Tkinter Project for Random Password Generator 
from tkinter import *
import random
import string

window = Tk()
window.title("Random Password Generator")
window.geometry("400x200")

def generate_password():
    length = int(length_entry.get())
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    password_label.config(text="Generated Password: " + password)

length_label = Label(window, text="Enter password length:")
length_label.pack()

length_entry = Entry(window)
length_entry.pack()

generate_button = Button(window, text="Generate Password", command=generate_password)
generate_button.pack()

password_label = Label(window, text="")
password_label.pack()

window.mainloop()