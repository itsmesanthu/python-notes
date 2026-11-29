# ============================================================
# 01. NORMAL METHOD
# ============================================================

numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number * number)

print(squares)

# Output:
# [1, 4, 9, 16, 25]


# ============================================================
# 02. USING map()
# ============================================================

numbers = [1, 2, 3, 4, 5]


def square(number):
    return number * number


result = map(square, numbers)

print(list(result))

# Output:
# [1, 4, 9, 16, 25]


# ============================================================
# 03. USING map() WITH LAMBDA
# ============================================================

numbers = [1, 2, 3, 4, 5]

result = list(map(lambda x: x * x, numbers))

print(result)


# Output:
# [1, 4, 9, 16, 25]


# ============================================================
# 04. CONVERT STRINGS TO INTEGERS
# ============================================================

values = ["10", "20", "30", "40"]

numbers = list(map(int, values))

print(numbers)

# Output:
# [10, 20, 30, 40]


# ============================================================
# 05. CONVERT NAMES TO UPPERCASE
# ============================================================

names = ["santhosh", "rahul", "priya"]

result = list(map(str.upper, names))

print(result)

# Output:
# ['SANTHOSH', 'RAHUL', 'PRIYA']


# ============================================================
# QUICK REVISION
# ============================================================

# map() transforms every item.
# Syntax: map(function, iterable)
# Convert its result using list() when you need a list.