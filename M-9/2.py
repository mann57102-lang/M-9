# PRODUCT LIST MANAGER
# Topics: read(n) | readlines() | Loop Through File | Filter Lines | Copy Even Lines

# PART 1 -- Preview File
n = int(input("How many characters do you want to read? "))

file = open("products.txt", "r")
print(file.read(n))
file.close()

print()

# PART 2 -- Read All Products
file = open("products.txt", "r")
products = file.readlines()
file.close()

print("Total products:", len(products))

for i in range(len(products)):
    print(i + 1, "->", products[i].strip())

print()

# PART 3 -- Filter Products
letter = input("Skip products starting with: ")

file = open("products.txt", "r")

for product in file:
    if product.startswith(letter):
        print("Skipped ->", product.strip())
    else:
        print("Kept ->", product.strip())

file.close()

print()

# PART 4 -- Copy Even Lines to a New File
file = open("products.txt", "r")
products = file.readlines()
file.close()

new_file = open("even-products.txt", "w")

for i in range(1, len(products), 2):
    new_file.write(products[i])

new_file.close()

print("Even product lines saved to even-products.txt")
