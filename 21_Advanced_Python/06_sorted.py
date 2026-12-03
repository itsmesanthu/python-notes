# ============================================================
# 01. SORT NUMBERS
# ============================================================

numbers = [5, 2, 8, 1, 3]

result = sorted(numbers)

print(result)

# Output:
# [1, 2, 3, 5, 8]


# ============================================================
# 02. DESCENDING ORDER
# ============================================================

numbers = [5, 2, 8, 1, 3]

result = sorted(numbers, reverse=True)

print(result)

# Output:
# [8, 5, 3, 2, 1]


# ============================================================
# 03. SORT STRINGS
# ============================================================

names = ["Santhosh", "Rahul", "Priya", "Amit"]

result = sorted(names)

print(result)

# Output:
# ['Amit', 'Priya', 'Rahul', 'Santhosh']


# ============================================================
# 04. SORT BY STRING LENGTH
# ============================================================

names = ["Santhosh", "Ram", "Priya", "Rahul"]

result = sorted(names, key=len)

print(result)

# Output:
# ['Ram', 'Priya', 'Rahul', 'Santhosh']


# ============================================================
# 05. SORT STUDENTS BY MARKS
# ============================================================

students = [
    ("Santhosh", 85),
    ("Rahul", 90),
    ("Priya", 92)
]

result = sorted(students, key=lambda student: student[1])

print(result)

# Output:
# [('Santhosh', 85), ('Rahul', 90), ('Priya', 92)]


# ============================================================
# 06. SORT STUDENTS BY MARKS DESCENDING
# ============================================================

result = sorted(
    students,
    key=lambda student: student[1],
    reverse=True
)

print(result)

# Output:
# [('Priya', 92), ('Rahul', 90), ('Santhosh', 85)]


# ============================================================
# 07. sorted() VS sort()
# ============================================================

numbers = [5, 2, 8, 1]

new_list = sorted(numbers)

print("Original:", numbers)
print("Sorted:", new_list)

# Output:
# Original: [5, 2, 8, 1]
# Sorted: [1, 2, 5, 8]

# sort() changes the original list.
# sorted() returns a new sorted list.


# ============================================================
# QUICK REVISION
# ============================================================

# sorted() returns a new sorted list.
# reverse=True sorts in descending order.
# key specifies the sorting rule.