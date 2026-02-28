# task 2

import re
from typing import Callable


def sum_profit(text: str, func: Callable):

    total = 0  # variable to store the total sum
    
    # Call the generator function and iterate through yielded numbers
    for number in func(text):
        total += number 
        
    return total 


def generator_numbers(text: str):    
    # Regex pattern:
    # -?          → optional minus sign
    # \d+         → one or more digits
    # (?:\.\d+)?  → optional decimal part

    pattern = r"-?\d+(?:\.\d+)?"
    
    # finditer returns an iterator of match objects (memory efficient)
    for match in re.finditer(pattern, text):
        # match.group() returns the matched string
        yield float(match.group())


text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
# Calculate total income using the generator function
total_income = sum_profit(text, generator_numbers)
# Print the result
print(f"Загальний дохід: {total_income}")