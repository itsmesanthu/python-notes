# ============================================================
# 01. IMPORT REDUCE
# ============================================================

from functools import reduce


# ============================================================
# 02. SUM OF NUMBERS
# ============================================================

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda a, b: a + b, numbers)

print(result)

# Output:
# 15


# ============================================================
# 03. HOW REDUCE WORKS
# ============================================================

# Step 1: 1 + 2 = 3
# Step 2: 3 + 3 = 6
# Step 3: 6 + 4 = 10
# Step 4: 10 + 5 = 15


# ============================================================
# 04. PRODUCT OF NUMBERS
# ============================================================

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda a, b: a * b, numbers)

print(result)

# Output:
# 120


# ============================================================
# 05. FIND THE LARGEST NUMBER
# ============================================================

numbers = [15, 40, 10, 80, 25]

largest = reduce(lambda a, b: a if a > b else b, numbers)

print(largest)

# Output:
# 80


# ============================================================
# 06. USING INITIAL VALUE
# ============================================================

numbers = [1, 2, 3, 4]

result = reduce(lambda a, b: a + b, numbers, 10)

print(result)

# Output:
# 20

# Explanation:
# Initial value = 10
# 10 + 1 + 2 + 3 + 4 = 20


# ============================================================
# QUICK REVISION
# ============================================================

# reduce() combines multiple items into one value.
# Import it from functools.
# It can also accept an initial value.