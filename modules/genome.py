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

    conditions = len(
        re.findall(r'\b(if|elif|else)\b|&&|\|\||==|!=|>=|<=', code)
    )

    comments = code.count("//") + code.count("/*")

    loc = len([line for line in code.splitlines() if line.strip()])

    # Density metrics
    loop_density = loops / loc if loc > 0 else 0
    condition_density = conditions / loc if loc > 0 else 0
    function_density = functions / loc if loc > 0 else 0
    comment_density = comments / loc if loc > 0 else 0

    return {
        "functions": functions,
        "variables": variables,
        "loops": loops,
        "conditions": conditions,
        "comments": comments,
        "loc": loc,

        # Density Features
        "loop_density": loop_density,
        "condition_density": condition_density,
        "function_density": function_density,
        "comment_density": comment_density,

        # Behavioural Features
        "uses_recursion": False,
        "uses_pointers": "*" in code,
        "uses_arrays": "[" in code and "]" in code,
        "uses_structures": "struct" in code,
        "uses_dynamic_memory": (
            "malloc" in code
            or "calloc" in code
            or "realloc" in code
            or "free(" in code
        ),
    }