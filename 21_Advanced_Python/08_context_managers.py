# ============================================================
# 01. USING with OPEN()
# ============================================================

with open("notes.txt", "w") as file:
    file.write("Learning Advanced Python")

# Python automatically closes the file
# when the with block finishes.


# ============================================================
# 02. WITHOUT CONTEXT MANAGER
# ============================================================

file = open("notes.txt", "w")

try:
    file.write("Learning Python")
finally:
    file.close()


# ============================================================
# 03. CHECK WHETHER FILE IS CLOSED
# ============================================================

with open("notes.txt", "w") as file:
    file.write("Python Context Manager")

    print(file.closed)

# Output inside with:
# False

print(file.closed)

# Output:
# True


# ============================================================
# 04. CREATE A CUSTOM CONTEXT MANAGER
# ============================================================

class MyContextManager:

    def __enter__(self):
        print("Entering the context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting the context")

        # False means exceptions are not suppressed.
        return False


with MyContextManager():
    print("Inside the context")

# Output:
# Entering the context
# Inside the context
# Exiting the context


# ============================================================
# 05. CONTEXT MANAGER WITH EXCEPTION
# ============================================================

class FileOperation:

    def __enter__(self):
        print("Resource opened")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Resource closed")
        return False


with FileOperation():
    print("Performing operation")
    # Uncomment to test exception handling:
    # raise ValueError("Something went wrong")

# Output when no exception:
# Resource opened
# Performing operation
# Resource closed


# ============================================================
# QUICK REVISION
# ============================================================

# A context manager manages resources.
# with starts the context.
# __enter__() runs when entering.
# __exit__() runs when leaving.
# Cleanup happens even if an exception occurs.