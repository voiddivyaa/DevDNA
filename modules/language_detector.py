def detect_language(filename, code):
    filename = filename.lower()

    if filename.endswith(".c"):
        return "C"

    elif filename.endswith(".cpp"):
        return "C++"

    elif filename.endswith(".py"):
        return "Python"

    elif "#include" in code:
        return "C/C++"

    elif "def " in code:
        return "Python"

    return "Unknown"