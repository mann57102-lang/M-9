# ── FILE HANDLING — Student Marks Record ─────────────────────────────────────
# Topics: open() | file modes r/w/a | read() | readlines() | write() | close()


# ── PART 1: Write student marks to a file ────────────────────────────────────
# 'w' mode creates a new file or overwrites an existing one.
record = open("student-marks.txt", "w")
record.write("Aarav - 88\n")
record.write("Priya - 95\n")
record.write("Rahul - 79\n")
record.close()
print("Student marks saved to student-marks.txt!")


# ── PART 2: Read the complete file ───────────────────────────────────────────
# 'r' mode opens the file for reading.
# read() returns the entire file content.
record = open("student-marks.txt", "r")
marks = record.read()

print("\n=== Student Marks ===")
print(marks)

record.close()


# ── PART 3: Count the total records ──────────────────────────────────────────
# readlines() returns each line as a list item.
record = open("student-marks.txt", "r")
students = record.readlines()

print(f"Total student records: {len(students)}")

record.close()


# ── PART 4: Add more student records ─────────────────────────────────────────
# 'a' mode appends data without deleting old content.
record = open("student-marks.txt", "a")
record.write("Sneha - 91\n")
record.write("Dev - 84\n")
record.close()

print("\n2 more student records added!")


# ── PART 5: Read the updated file ────────────────────────────────────────────
record = open("student-marks.txt", "r")

print("\n=== Updated Student Marks ===")
print(record.read())

record.close()
