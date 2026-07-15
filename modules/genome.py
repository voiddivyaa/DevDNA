import re

def generate_genome(code):
    functions = len(
        re.findall(
            r'\b(?:int|void|float|double|char)\s+\w+\s*\([^)]*\)\s*\{',
            code,
        )
    )

    variables = re.findall(
        r'\b(?:int|float|double|char)\s+([^;]+);',
        code
    )

    variable_count = 0

    for var in variables:
        var = var.split("=")[0]
        variable_count += len(var.split(","))

    variables = variable_count

    loops = len(re.findall(r'\b(for|while)\b', code))

    conditions = len(re.findall(
    r'\b(if|elif|else)\b|&&|\|\||==|!=|>=|<=',code))

    comments = code.count("//") + code.count("/*")

    loc = len(
        [line for line in code.splitlines() if line.strip()]
    )

    return {
        "functions": functions,
        "variables": variables,
        "loops": loops,
        "conditions": conditions,
        "comments": comments,
        "loc": loc,
    }