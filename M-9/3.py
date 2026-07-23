# LIBRARY FILE MANAGER
# Topics: with open() | split() | os.path.exists() | os.remove() | File Merge

import os

# PART 1 -- Read Book List with Auto-Close
print("=== Fiction Books ===")

with open("fiction-books.txt", "r") as file:
    for line in file:
        print(line.strip())

print()

# PART 2 -- Count Words in Each Line
print("=== Book Title Word Count ===")

with open("nonfiction-books.txt", "r") as file:
    for line in file:
        words = line.split()
        print(len(words), "words ->", line.strip())

print()

# PART 3 -- Check and Merge Files
print("=== Merging Book Lists ===")

if os.path.exists("library-books.txt"):
    print("library-books.txt already exists - overwriting")
else:
    print("library-books.txt not found - creating now")

content = ""

with open("fiction-books.txt", "r") as file:
    content += "--- fiction-books.txt ---\n"
    content += file.read() + "\n"

with open("nonfiction-books.txt", "r") as file:
    content += "--- nonfiction-books.txt ---\n"
    content += file.read() + "\n"

with open("library-books.txt", "w") as output:
    output.write(content)

print("Saved to library-books.txt")

print()

# PART 4 -- Delete the Merged File
if os.path.exists("library-books.txt"):
    os.remove("library-books.txt")
    print("library-books.txt deleted.")
else:
    print("library-books.txt does not exist.")
