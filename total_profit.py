# Homework 8, Task 2: Create a function that extracts real numbers from text string (using regex) and calculates total sum.
# Regex and generators usage is mandatory.
# Assume, that all numbers are real with 2 characters after the separator (dot), and each number is separated with spaces.

# Let's try to use as lazy way as possible, so we will not store the list of numbers in explicit form anywhere.

import re
from typing import Callable

# Precompile regex once to use it for each generator_numbers() call
pattern = re.compile(r"(?<=\s)\d+\.\d{2}(?=\s)")

# Define a function to parse string using precompiled regex and create generator from parsed numbers
def generator_numbers(text: str):
    # Use for loop to iterate generator and yield each number. Use finditer to find all matches for precompiled pattern
    for number in pattern.finditer(text):
        # Each number is parsed as a string, so we should convert it to float before return
        yield float(number.group())

# Define a function to calculate total sum (profit)
def sum_profit(text: str, function: Callable):
    # Initialize variable for total profit
    total_profit = 0.0
    # Call generator_numbers() for provided text and iterate through real numbers
    for number in function(text):
        # And add next number to total_profit
        total_profit += number
    
    return total_profit
    