from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

# ---------------- MAIN WINDOW ----------------
root = Tk()
root.title("Student Grade Calculator")
root.configure(bg="light yellow")
root.geometry("650x400")

# ---------------- IMAGE ----------------
upload = Image.open("student.jpg")      # Replace with your image
upload = upload.resize((300, 300))

image = ImageTk.PhotoImage(upload)

img_label = Label(root, image=image, bg="light yellow")
img_label.place(x=180, y=20)

heading = Label(
    root,
    text="Welcome to Student Grade Calculator",
    bg="light yellow",
    font=("Arial", 12, "bold")
)
heading.place(relx=0.5, y=340, anchor=CENTER)


# ---------------- MESSAGE BOX ----------------
def message():
    msg = messagebox.showinfo(
        "Welcome",
        "Do you want to calculate the student's grade?"
    )

    if msg == "ok":
        grade_window()


# ---------------- BUTTON ----------------
start_btn = Button(
    root,
    text="Start",
    command=message,
    bg="green",
    fg="white"
)

start_btn.place(x=290, y=365)


# ---------------- TOP WINDOW ----------------
def grade_window():

    top = Toplevel()

    top.title("Grade Calculator")
    top.geometry("600x350")
    top.configure(bg="light blue")

    # Labels
    mark_label = Label(top, text="Enter Total Marks:", bg="light blue")
    mark_label.place(x=210, y=40)

    mark_entry = Entry(top)
    mark_entry.place(x=200, y=70)

    result = Label(
        top,
        text="Student Result",
        bg="light blue",
        font=("Arial", 11, "bold")
    )
    result.place(x=220, y=140)

    grade_lbl = Label(top, text="Grade", bg="light blue")
    grade_lbl.place(x=170, y=190)

    status_lbl = Label(top, text="Status", bg="light blue")
    status_lbl.place(x=170, y=230)

    grade_box = Entry(top)
    grade_box.place(x=250, y=190)

    status_box = Entry(top)
    status_box.place(x=250, y=230)

    # ---------------- CALCULATE FUNCTION ----------------
    def calculate():

        try:

            marks = int(mark_entry.get())

            if marks >= 90:
                grade = "A"
                status = "Excellent"

            elif marks >= 75:
                grade = "B"
                status = "Very Good"

            elif marks >= 60:
                grade = "C"
                status = "Good"

            elif marks >= 40:
                grade = "D"
                status = "Pass"

            else:
                grade = "F"
                status = "Fail"

            grade_box.delete(0, END)
            status_box.delete(0, END)

            grade_box.insert(END, grade)
            status_box.insert(END, status)

        except ValueError:
            messagebox.showerror("Error", "Please enter valid marks.")

    # ---------------- BUTTON ----------------
    calculate_btn = Button(
        top,
        text="Calculate",
        command=calculate,
        bg="green",
        fg="white"
    )

    calculate_btn.place(x=240, y=105)


# ---------------- RUN PROGRAM ----------------
root.mainloop()
