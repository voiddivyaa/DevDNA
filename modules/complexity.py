import re


def estimate_time_complexity(code):
    for_loops = len(re.findall(r"\bfor\b", code))
    while_loops = len(re.findall(r"\bwhile\b", code))

    total_loops = for_loops + while_loops

    # No loop
    if total_loops == 0:
        return "O(1)"

    # Single loop
    if total_loops == 1:
        return "O(n)"

    # Insertion Sort
    if "key" in code and "while" in code:
        return "O(n²)"

    # Nested loops
    if for_loops >= 2:
        return "O(n²)"

    return "O(n²)"


def estimate_space_complexity(code):
    code = code.lower()

    # 2D array
    if "][" in code:
        return "O(n²)"

    # Temporary arrays (Merge Sort etc.)
    if "temp[" in code or "temp [" in code:
        return "O(n)"

    # Dynamic allocation
    if "malloc" in code or "calloc" in code:
        return "O(n)"

    # Default: no significant extra space
    return "O(1)"