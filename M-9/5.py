# pet-gallery.py
# Activity: My Pet Gallery
# Lesson: Tkinter Widgets | Grade 4-6

# -------------------------------------------------------
# PART 1 - Import libraries and create the main window
# -------------------------------------------------------
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

window = Tk()
window.title("My Pet Gallery")
window.geometry("400x420")

# -------------------------------------------------------
# PART 2 - Add a title and display an image
# -------------------------------------------------------
title = Label(window,
              text="My Pet Gallery",
              fg="white",
              bg="darkgreen",
              width=40)
title.pack(pady=10)

image_file = Image.open("pet.jpg")      # Replace with your image name
image_file = image_file.resize((300, 180))

photo = ImageTk.PhotoImage(image_file)

picture = Label(window, image=photo)
picture.pack(pady=5)

# -------------------------------------------------------
# PART 3 - Create a button to show a message box
# -------------------------------------------------------


def pet_message():
    messagebox.showinfo("Cute!", "Your pet looks adorable!")


react_button = Button(window,
                      text="Pet Reaction",
                      bg="blue",
                      fg="white",
                      command=pet_message)

react_button.pack(pady=5)

# -------------------------------------------------------
# PART 4 - Open another window with pet details
# -------------------------------------------------------


def pet_details():
    top = Toplevel()
    top.title("Pet Details")
    top.geometry("250x150")

    name = Label(top, text="Pet Name: Bruno")
    name.pack(pady=10)

    animal = Label(top, text="Animal: Dog")
    animal.pack()

    age = Label(top, text="Age: 3 Years")
    age.pack()


details_button = Button(window,
                        text="View Pet Details",
                        bg="orange",
                        fg="white",
                        command=pet_details)

details_button.pack(pady=5)

# -------------------------------------------------------
# PART 5 - Run the application
# -------------------------------------------------------
window.mainloop()
