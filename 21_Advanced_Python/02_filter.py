# ============================================================
# 01. GET EVEN NUMBERS
# ============================================================

numbers = [1, 2, 3, 4, 5, 6]


def is_even(number):
    return number % 2 == 0


result = filter(is_even, numbers)

print(list(result))

# Output:
# [2, 4, 6]


# ============================================================
# 02. USING LAMBDA
# ============================================================

numbers = [1, 2, 3, 4, 5, 6]

result = list(filter(lambda x: x % 2 == 0, numbers))

print(result)

# Output:
# [2, 4, 6]


# ============================================================
# 03. GET NUMBERS GREATER THAN 10
# ============================================================

numbers = [5, 12, 8, 20, 15, 3]

result = list(filter(lambda x: x > 10, numbers))

print(result)

# Output:
# [12, 20, 15]


# ============================================================
# 04. FILTER NAMES BY LENGTH
# ============================================================

names = ["Ram", "Santhosh", "Priya", "Rahul"]

result = list(filter(lambda name: len(name) > 4, names))

print(result)

# Output:
# ['Santhosh', 'Priya', 'Rahul']


# ============================================================
# 05. FILTER PASSING STUDENTS
# ============================================================

marks = [35, 80, 45, 90, 25, 70]

passed = list(filter(lambda mark: mark >= 40, marks))

print(passed)

# Output:
# [80, 45, 90, 70]


# ============================================================
# QUICK REVISION
# ============================================================

# filter() selects items based on a condition.
# True  -> Keep the item.
# False -> Exclude the item.
