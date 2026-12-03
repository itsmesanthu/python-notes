# ============================================================
# 01. BASIC LIST UNPACKING
# ============================================================

numbers = [10, 20, 30]

a, b, c = numbers

print(a)
print(b)
print(c)

# Output:
# 10
# 20
# 30


# ============================================================
# 02. TUPLE UNPACKING
# ============================================================

student = ("Santhosh", 22, 85)

name, age, marks = student

print(name)
print(age)
print(marks)

# Output:
# Santhosh
# 22
# 85


# ============================================================
# 03. USING * TO COLLECT REMAINING VALUES
# ============================================================

numbers = [10, 20, 30, 40, 50]

first, *middle, last = numbers

print(first)
print(middle)
print(last)

# Output:
# 10
# [20, 30, 40]
# 50


# ============================================================
# 04. IGNORE UNWANTED VALUES
# ============================================================

student = ("Santhosh", 22, "Bengaluru")

name, _, city = student

print(name)
print(city)

# Output:
# Santhosh
# Bengaluru


# ============================================================
# 05. SWAP TWO VARIABLES
# ============================================================

a = 10
b = 20

a, b = b, a

print(a)
print(b)

# Output:
# 20
# 10


# ============================================================
# 06. UNPACKING IN FUNCTION ARGUMENTS
# ============================================================

def add(a, b, c):
    return a + b + c


numbers = [10, 20, 30]

result = add(*numbers)

print(result)

# Output:
# 60


# ============================================================
# 07. DICTIONARY UNPACKING
# ============================================================

student = {
    "name": "Santhosh",
    "age": 22
}

def display_student(name, age):
    print(name, age)


display_student(**student)

# Output:
# Santhosh 22


# ============================================================
# QUICK REVISION
# ============================================================

# Unpacking assigns collection values to variables.
# * collects multiple remaining values.
# _ is commonly used for ignored values.
# * unpacks positional arguments.
# ** unpacks dictionary keyword arguments.