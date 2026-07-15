def detect_algorithm(code):
    code = code.lower()

    # Insertion Sort
    if "key" in code and "arr[j + 1] = key" in code:
        return "Insertion Sort"

    # Bubble Sort
    elif "arr[j] > arr[j + 1]" in code:
        return "Bubble Sort"

    # Selection Sort
    elif "min_index" in code:
        return "Selection Sort"

    # Linear Search
    elif "if(arr[i]" in code or "if (arr[i]" in code:
        return "Linear Search"

    # Binary Search
    elif "mid" in code and "low" in code and "high" in code:
        return "Binary Search"

    return "Unknown"

    