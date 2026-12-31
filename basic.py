# 1. IMPORTS
# Bring in external libraries or built-in modules at the very top of your file.
import math
import datetime


# 2. CONSTANTS & GLOBAL VARIABLES
# Constants are written in ALL_CAPS by convention to show they shouldn't change.
PI = 3.14159
GREETING_PREFIX = "Hello"


# 3. FUNCTIONS
# Functions group reusable code. Always define them before calling them.
def calculate_circle_area(radius: float) -> float:
    """Calculates the area of a circle given its radius."""  # Docstring (explains the function)
    if radius < 0:
        return 0.0
    return math.pi * (radius ** 2)


def process_items(items: list) -> None:
    """Demonstrates loops and conditional logic."""
    for index, item in enumerate(items):
        # Conditional logic (if / elif / else)
        if item == "skip":
            continue  # Jumps to the next iteration of the loop
        elif item == "stop":
            break     # Exits the loop completely
        else:
            print(f"Item {index}: {item}")


# 4. MAIN EXECUTION BLOCK
def main():
    """The main entry point where the program logic runs."""
    
    # --- Variables & Data Types ---
    user_name = "Alex"                 # String (text)
    user_age = 28                      # Integer (whole number)
    is_active = True                   # Boolean (True or False)
    scores = [88, 92, 79, 95]          # List (ordered, changeable collection)
    user_info = {                      # Dictionary (key-value pairs)
        "role": "Developer",
        "level": "Beginner"
    }

    # --- Output (f-strings) ---
    # f-strings let you embed variables directly inside text using curly braces {}
    print(f"{GREETING_PREFIX}, {user_name}! You are {user_age} years old.")
    print(f"Role: {user_info['role']} | Active: {is_active}")

    # --- Calling Functions ---
    radius = 5.0
    area = calculate_circle_area(radius)
    print(f"Area of a circle with radius {radius}: {area:.2f}")  # :.2f rounds to 2 decimals

    # --- Loops & Conditionals ---
    print("\nProcessing tasks:")
    tasks = ["setup", "skip", "code", "stop", "deploy"]
    process_items(tasks)

    # --- Error Handling (Try / Except) ---
    # Prevents your program from crashing if something goes wrong
    print("\nTesting error handling:")
    try:
        result = 10 / 0
    except ZeroDivisionError:
        print("Error: You cannot divide by zero!")


# 5. ENTRY POINT GUARD
# This ensures main() only runs when you execute this specific file directly,
# and NOT if this file is imported into another script.
if __name__ == "__main__":
    main()

