# ============================================================
# 01. NORMAL METHOD
# ============================================================

names = ["Santhosh", "Rahul", "Priya"]

for i in range(len(names)):
    print(i, names[i])

# Output:
# 0 Santhosh
# 1 Rahul
# 2 Priya


# ============================================================
# 02. USING enumerate()
# ============================================================

names = ["Santhosh", "Rahul", "Priya"]

for index, name in enumerate(names):
    print(index, name)

# Output:
# 0 Santhosh
# 1 Rahul
# 2 Priya


# ============================================================
# 03. START INDEX FROM 1
# ============================================================

for index, name in enumerate(names, start=1):
    print(index, name)

# Output:
# 1 Santhosh
# 2 Rahul
# 3 Priya


# ============================================================
# 04. NUMBERED TASK LIST
# ============================================================

tasks = ["Learn Python", "Practice SQL", "Build Django Project"]

for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")

# Output:
# 1. Learn Python
# 2. Practice SQL
# 3. Build Django Project


# ============================================================
# 05. CONVERT ENUMERATE INTO A LIST
# ============================================================

fruits = ["Apple", "Mango", "Orange"]

result = list(enumerate(fruits))

print(result)

# Output:
# [(0, 'Apple'), (1, 'Mango'), (2, 'Orange')]


# ============================================================
# QUICK REVISION
# ============================================================

# enumerate() gives index and value.
# Default starting index is 0.
# Use start=1 for numbering from 1.