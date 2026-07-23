# student-feedback-form.py
# Activity: Student Feedback Form
# Lesson: Tkinter in Python | Grade 4-6

# -------------------------------------------------------
# PART 1 - Import Tkinter and create the window
# -------------------------------------------------------
from tkinter import *

window = Tk()
window.title("Student Feedback Form")
window.geometry("420x400")

# -------------------------------------------------------
# PART 2 - Add a heading Label using grid
# -------------------------------------------------------
heading = Label(window,
                text="Student Feedback Form",
                fg="white",
                bg="darkgreen",
                width=40)

heading.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

# -------------------------------------------------------
# PART 3 - Add Subject and Rating Labels with Entry boxes
# -------------------------------------------------------
subject_label = Label(window,
                      text="Favorite Subject:",
                      fg="black",
                      bg="white")

subject_label.grid(row=1, column=0, padx=10, pady=5)

subject_entry = Entry(window,
                      fg="blue",
                      bg="lightcyan",
                      width=25)

subject_entry.grid(row=1, column=1, padx=10, pady=5)

rating_label = Label(window,
                     text="Rating (1-10):",
                     fg="black",
                     bg="white")

rating_label.grid(row=2, column=0, padx=10, pady=5)

rating_entry = Entry(window,
                     fg="blue",
                     bg="lightcyan",
                     width=25)

rating_entry.grid(row=2, column=1, padx=10, pady=5)

# -------------------------------------------------------
# PART 4 - Add a Frame with a Text box for Comments
# -------------------------------------------------------
comment_frame = Frame(window,
                      relief=RAISED,
                      borderwidth=3)

comment_frame.grid(row=3,
                   column=0,
                   columnspan=2,
                   padx=10,
                   pady=5)

comment_label = Label(comment_frame,
                      text="Comments:")

comment_label.pack()

comment_text = Text(comment_frame,
                    fg="brown",
                    bg="lightyellow",
                    width=40,
                    height=5)

comment_text.pack()

# -------------------------------------------------------
# PART 5 - Add a Submit Button
# -------------------------------------------------------
submit_button = Button(window,
                       text="Submit Feedback",
                       bg="darkgreen",
                       fg="white",
                       width=20)

submit_button.grid(row=4,
                   column=0,
                   columnspan=2,
                   padx=10,
                   pady=10)

# -------------------------------------------------------
# PART 6 - Run the Window
# -------------------------------------------------------
window.mainloop()
