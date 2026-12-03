# ============================================================
# 01. COMBINE TWO LISTS
# ============================================================
8
names = ["Santhosh" "Rahul", "Priya"]
marks = [85, 90, 92]

result = list(zip(names, marks))

print(result)

# Output:
# [('Santhosh', 85), ('Rahul', 90), ('Priya', 92)]


# ============================================================
# 02. USING zip() WITH A LOOP
# ============================================================

for name, mark in zip(names, marks):
    print(name, mark)

# Output:
# Santhosh 85
# Rahul 90
# Priya 92


# ============================================================
# 03. COMBINE THREE LISTS
# ============================================================

names = ["Santhosh", "Rahul", "Priya"]
marks = [85, 90, 92]
cities = ["Bengaluru", "Mysuru", "Mandya"]

result = list(zip(names, marks, cities))

print(result)

# Output:
# [
#   ('Santhosh', 85, 'Bengaluru'),
#   ('Rahul', 90, 'Mysuru'),
#   ('Priya', 92, 'Mandya')
# ]


# ============================================================
# 04. UNEQUAL LENGTH LISTS
# ============================================================

numbers = [10, 20, 30]
letters = ["A", "B"]

result = list(zip(numbers, letters))

print(result)

# Output:
# [(10, 'A'), (20, 'B')]

# zip() stops at the shortest iterable by default.


# ============================================================
# 05. UNZIP USING *
# ============================================================

students = [
    ("Santhosh", 85),
    ("Rahul", 90),
    ("Priya", 92)
]

names, marks = zip(*students)

print(names)
print(marks)

# Output:
# ('Santhosh', 'Rahul', 'Priya')
# (85, 90, 92)


# ============================================================
# QUICK REVISION
# ============================================================

# zip() combines corresponding elements.
# It can combine two or more iterables.
# By default, it stops at the shortest iterable.