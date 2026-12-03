# ============================================================
# 01. BASIC TYPE HINTS
# ============================================================

def add(a: int, b: int) -> int:
    return a + b


result = add(10, 20)

print(result)

# Output:
# 30


# ============================================================
# 02. STRING TYPE HINT
# ============================================================

def greet(name: str) -> str:
    return f"Hello, {name}"


print(greet("Santhosh"))

# Output:
# Hello, Santhosh


# ============================================================
# 03. FLOAT TYPE HINT
# ============================================================

def calculate_percentage(marks: float, total: float) -> float:
    return (marks / total) * 100


result = calculate_percentage(450, 500)

print(result)

# Output:
# 90.0


# ============================================================
# 04. BOOLEAN TYPE HINT
# ============================================================

def is_passed(marks: int) -> bool:
    return marks >= 40


print(is_passed(85))
print(is_passed(30))

# Output:
# True
# False


# ============================================================
# 05. LIST TYPE HINT
# ============================================================

def calculate_total(numbers: list[int]) -> int:
    return sum(numbers)


marks = [80, 90, 85]

print(calculate_total(marks))

# Output:
# 255


# ============================================================
# 06. OPTIONAL TYPE
# ============================================================

def display_name(name: str | None) -> None:

    if name is None:
        print("Name not provided")
    else:
        print(name)


display_name("Santhosh")
display_name(None)

# Output:
# Santhosh
# Name not provided


# ============================================================
# 07. FUNCTION WITH MULTIPLE TYPE HINTS
# ============================================================

def student_details(
    name: str,
    age: int,
    marks: float
) -> str:

    return f"{name}, {age}, {marks}"


result = student_details("Santhosh", 22, 85.5)

print(result)

# Output:
# Santhosh, 22, 85.5


# ============================================================
# QUICK REVISION
# ============================================================

# parameter: type describes an expected parameter type.
# -> type describes an expected return type.
# None means the function does not return a meaningful value.
# Type hints are not automatically enforced at runtime.