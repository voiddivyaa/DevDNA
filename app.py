import streamlit as st
import requests
import json
import re

from modules.language_detector import detect_language
from modules.complexity import (
    estimate_time_complexity,
    estimate_space_complexity
)
from modules.algorithm_detector import detect_algorithm
from modules.genome import generate_genome


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="DevDNA",
    page_icon="🧬",
    layout="wide"
)


# ============================================================
# GEMMA 4 ENGINE
# ============================================================

def ask_gemma(prompt):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma4",
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )

    if response.status_code != 200:
        raise Exception(response.text)

    return response.json()["response"]


# ============================================================
# SINGLE CODE AI REVIEW
# ============================================================

def single_code_review(code, language, algorithm, time_complexity,
                       space_complexity, genome):

    prompt = f"""
You are Gemma 4, the AI intelligence engine of DevDNA.

Perform an intelligent review of the following code.

This is NOT just a generic code review.

Analyze:

1. Coding style
2. Problem-solving approach
3. Algorithmic choices
4. Code quality
5. Possible bugs or logical risks
6. Efficiency
7. Readability
8. Maintainability
9. Strengths
10. Improvements

Return your answer in exactly this structure:

## 🧠 Coding Pattern
Describe the coding pattern visible in this code.

## 🧩 Problem-Solving Style
Describe how the programmer appears to approach the problem.

## ⚡ Algorithmic Analysis
Discuss the algorithmic approach and efficiency.

## ✅ Strengths
- Strength 1
- Strength 2
- Strength 3

## ⚠️ Potential Issues
- Issue 1
- Issue 2
- Issue 3

## 🚀 Improvement Suggestions
- Suggestion 1
- Suggestion 2
- Suggestion 3

## 🧬 Code DNA
Give a short unique fingerprint of this code.

--------------------------------------------------

LANGUAGE:
{language}

DETECTED ALGORITHM:
{algorithm}

TIME COMPLEXITY:
{time_complexity}

SPACE COMPLEXITY:
{space_complexity}

STATIC GENOME:
{json.dumps(genome, indent=2)}

--------------------------------------------------

SOURCE CODE:

{code}
"""

    return ask_gemma(prompt)


# ============================================================
# DEVELOPER DNA ANALYSIS
# ============================================================

def developer_dna_review(developer_dna, code_samples):

    prompt = f"""
You are Gemma 4, the intelligence engine of DevDNA.

DevDNA discovers the unique coding fingerprint of a developer.

You are given multiple code samples written by the same developer.

Your task is NOT to review each code independently.

Instead, identify recurring patterns across the developer's code.

Analyze:

1. Problem-solving style
2. Algorithmic preferences
3. Control-flow habits
4. Naming behaviour
5. Modularity preferences
6. Complexity habits
7. Recurring strengths
8. Recurring weaknesses
9. Developer archetype
10. Unique coding fingerprint

Return the result in exactly this structure:

## 🧬 Developer Archetype
Give the developer a meaningful and creative archetype name.

## 💻 Coding Style
Describe the developer's general coding style.

## 🧠 Problem-Solving Pattern
Describe how this developer tends to approach problems.

## ⚡ Algorithmic Behaviour
Describe recurring algorithmic preferences.

## 🏗️ Structural DNA
Discuss functions, loops, conditions, modularity and complexity patterns.

## ✍️ Naming DNA
Discuss variable and function naming behaviour.

## ✅ Recurring Strengths
- Strength 1
- Strength 2
- Strength 3

## ⚠️ Recurring Weaknesses
- Weakness 1
- Weakness 2
- Weakness 3

## 🧬 Unique Coding Fingerprint
Write a concise fingerprint of this developer.

## 📊 Final Developer DNA Summary
Write a concise final summary.

--------------------------------------------------

AGGREGATED DEVELOPER DNA:

{json.dumps(developer_dna, indent=2)}

--------------------------------------------------

CODE SAMPLE DATA:

{json.dumps(code_samples, indent=2)}
"""

    return ask_gemma(prompt)


# ============================================================
# HEADER
# ============================================================

st.title("🧬 DevDNA")

st.subheader(
    "Every Developer Has a Pattern. Discover Yours."
)

st.write(
    "Analyze a single code file or discover the unique coding "
    "fingerprint of a developer from multiple code samples."
)


# ============================================================
# MODE SELECTION
# ============================================================

st.markdown("---")

mode = st.radio(
    "Choose Analysis Mode",
    [
        "🤖 Single Code AI Review",
        "🧬 Developer DNA Analysis"
    ],
    horizontal=True
)


# ============================================================
# FEATURE 1: SINGLE CODE REVIEW
# ============================================================

if mode == "🤖 Single Code AI Review":

    st.markdown("## 🤖 Single Code AI Review")

    st.write(
        "Upload one code file and let Gemma 4 analyse its "
        "coding pattern, quality and improvement areas."
    )

    uploaded_file = st.file_uploader(
        "📂 Upload one code file",
        type=["c", "cpp", "py"],
        key="single_file"
    )

    pasted_code = st.text_area(
        "Or paste your code here",
        height=250,
        key="single_code"
    )

    if st.button(
        "🔍 Analyse Code",
        key="single_analyse"
    ):

        code = ""

        filename = ""

        if uploaded_file is not None:

            code = uploaded_file.read().decode(
                "utf-8",
                errors="ignore"
            )

            filename = uploaded_file.name

        elif pasted_code.strip():

            code = pasted_code

            filename = "Pasted Code"

        else:

            st.warning(
                "⚠️ Please upload a code file or paste code."
            )

        if code.strip():

            # --------------------------------------------
            # STATIC ANALYSIS
            # --------------------------------------------

            language = detect_language(
                filename,
                code
            )

            algorithm = detect_algorithm(
                code
            )

            time_complexity = estimate_time_complexity(
                code
            )

            space_complexity = estimate_space_complexity(
                code
            )

            genome = generate_genome(
                code,
            )

            # --------------------------------------------
            # HEADER RESULT
            # --------------------------------------------

            st.success(
                "✅ Code successfully analysed!"
            )

            st.markdown(
                "## 📊 Static Code Analysis"
            )

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.metric(
                    "Language",
                    language
                )

            with col2:

                st.metric(
                    "Algorithm",
                    algorithm
                )

            with col3:

                st.metric(
                    "Time Complexity",
                    time_complexity
                )

            with col4:

                st.metric(
                    "Space Complexity",
                    space_complexity
                )

            # --------------------------------------------
            # CODE GENOME
            # --------------------------------------------

            st.markdown(
                "## 🧬 Code Genome"
            )

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.metric(
                    "Functions",
                    genome["functions"]
                )

            with col2:

                st.metric(
                    "Variables",
                    genome["variables"]
                )

            with col3:

                st.metric(
                    "Loops",
                    genome["loops"]
                )

            with col4:

                st.metric(
                    "Conditions",
                    genome["conditions"]
                )

            st.markdown(
                "### 🔍 Behavioural Features"
            )

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.write(
                    "🔁 Recursion:",
                    genome["uses_recursion"]
                )

            with col2:

                st.write(
                    "👉 Pointers:",
                    genome["uses_pointers"]
                )

            with col3:

                st.write(
                    "📦 Arrays:",
                    genome["uses_arrays"]
                )

            with col4:

                st.write(
                    "🏗️ Structures:",
                    genome["uses_structures"]
                )

            # --------------------------------------------
            # GEMMA 4 REVIEW
            # --------------------------------------------

            st.markdown(
                "## 🤖 Gemma 4 AI Review"
            )

            with st.spinner(
                "🧠 Gemma 4 is analysing the code..."
            ):

                try:

                    review = single_code_review(
                        code,
                        language,
                        algorithm,
                        time_complexity,
                        space_complexity,
                        genome
                    )

                    st.markdown(
                        review
                    )

                except Exception as error:

                    st.error(
                        f"Gemma 4 Error: {error}"
                    )


# ============================================================
# FEATURE 2: DEVELOPER DNA
# ============================================================

else:

    st.markdown(
        "## 🧬 Developer DNA Analysis"
    )

    st.write(
        "Upload multiple code samples written by the same "
        "developer to discover recurring coding patterns."
    )

    uploaded_files = st.file_uploader(
        "📂 Upload multiple code samples",
        type=["c", "cpp", "py"],
        accept_multiple_files=True,
        key="multiple_files"
    )

    if st.button(
        "🧬 Discover Developer DNA",
        key="dna_analyse"
    ):

        if not uploaded_files:

            st.warning(
                "⚠️ Please upload multiple code samples."
            )

        else:

            all_genomes = []

            code_samples = []

            progress = st.progress(0)

            # --------------------------------------------
            # ANALYSE EACH CODE
            # --------------------------------------------

            for index, uploaded_file in enumerate(
                uploaded_files
            ):

                code = uploaded_file.read().decode(
                    "utf-8",
                    errors="ignore"
                )

                language = detect_language(
                    uploaded_file.name,
                    code
                )

                genome = generate_genome(
                    code,
                    )

                all_genomes.append(
                    genome
                )

                code_samples.append({

                    "filename":
                    uploaded_file.name,

                    "language":
                    language,

                    "features":
                    genome

                })

                progress.progress(
                    (index + 1)
                    /
                    len(uploaded_files)
                )

            # --------------------------------------------
            # AGGREGATED DNA
            # --------------------------------------------

            total_samples = len(
                all_genomes
            )

            developer_dna = {

                "total_code_samples":
                total_samples,

                "average_functions":
                round(
                    sum(
                        genome["functions"]
                        for genome in all_genomes
                    )
                    /
                    total_samples,
                    2
                ),

                "average_variables":
                round(
                    sum(
                        genome["variables"]
                        for genome in all_genomes
                    )
                    /
                    total_samples,
                    2
                ),

                "average_loops":
                round(
                    sum(
                        genome["loops"]
                        for genome in all_genomes
                    )
                    /
                    total_samples,
                    2
                ),

                "average_conditions":
                round(
                    sum(
                        genome["conditions"]
                        for genome in all_genomes
                    )
                    /
                    total_samples,
                    2
                ),

                "average_loc":
                round(
                    sum(
                        genome["loc"]
                        for genome in all_genomes
                    )
                    /
                    total_samples,
                    2
                ),

                "average_loop_density":
                round(
                    sum(
                        genome["loop_density"]
                        for genome in all_genomes
                    )
                    /
                    total_samples,
                    4
                ),

                "average_condition_density":
                round(
                    sum(
                        genome["condition_density"]
                        for genome in all_genomes
                    )
                    /
                    total_samples,
                    4
                ),

                "average_function_density":
                round(
                    sum(
                        genome["function_density"]
                        for genome in all_genomes
                    )
                    /
                    total_samples,
                    4
                ),

                "average_comment_density":
                round(
                    sum(
                        genome["comment_density"]
                        for genome in all_genomes
                    )
                    /
                    total_samples,
                    4
                ),

                "recursion_usage":
                sum(
                    genome["uses_recursion"]
                    for genome in all_genomes
                ),

                "pointer_usage":
                sum(
                    genome["uses_pointers"]
                    for genome in all_genomes
                ),

                "array_usage":
                sum(
                    genome["uses_arrays"]
                    for genome in all_genomes
                ),

                "structure_usage":
                sum(
                    genome["uses_structures"]
                    for genome in all_genomes
                )

            }

            # --------------------------------------------
            # STATIC DNA DISPLAY
            # --------------------------------------------

            st.success(
                f"✅ {total_samples} code samples analysed!"
            )

            st.markdown(
                "## 🧬 Static Developer DNA"
            )

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.metric(
                    "Avg Functions",
                    developer_dna[
                        "average_functions"
                    ]
                )

            with col2:

                st.metric(
                    "Avg Loops",
                    developer_dna[
                        "average_loops"
                    ]
                )

            with col3:

                st.metric(
                    "Avg Conditions",
                    developer_dna[
                        "average_conditions"
                    ]
                )

            with col4:

                st.metric(
                    "Avg Lines",
                    developer_dna[
                        "average_loc"
                    ]
                )

            # --------------------------------------------
            # BEHAVIOURAL DNA
            # --------------------------------------------

            st.markdown(
                "### 🔍 Behavioural DNA"
            )

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.write(
                    "🔁 Recursion Usage:",
                    developer_dna[
                        "recursion_usage"
                    ],
                    "samples"
                )

            with col2:

                st.write(
                    "👉 Pointer Usage:",
                    developer_dna[
                        "pointer_usage"
                    ],
                    "samples"
                )

            with col3:

                st.write(
                    "📦 Array Usage:",
                    developer_dna[
                        "array_usage"
                    ],
                    "samples"
                )

            with col4:

                st.write(
                    "🏗️ Structure Usage:",
                    developer_dna[
                        "structure_usage"
                    ],
                    "samples"
                )

            # --------------------------------------------
            # INDIVIDUAL GENOMES
            # --------------------------------------------

            with st.expander(
                "📊 View Individual Code Genomes"
            ):

                for sample in code_samples:

                    st.write(
                        f"### {sample['filename']}"
                    )

                    st.write(
                        f"Language: "
                        f"{sample['language']}"
                    )

                    st.json(
                        sample["features"]
                    )

            # --------------------------------------------
            # GEMMA 4 DNA ANALYSIS
            # --------------------------------------------

            st.markdown(
                "## 🤖 Gemma 4 Developer Intelligence"
            )

            with st.spinner(
                "🧠 Gemma 4 is discovering the "
                "developer's coding DNA..."
            ):

                try:

                    dna_report = developer_dna_review(
                        developer_dna,
                        code_samples
                    )

                    st.markdown(
                        dna_report
                    )

                except Exception as error:

                    st.error(
                        f"Gemma 4 Error: {error}"
                    )
                    # --------------------------------------------
            # FINAL RESULT
            # --------------------------------------------

            st.markdown("---")

            st.success(
                """
🧬 Developer DNA successfully extracted.

Static analysis identified recurring coding patterns.
Gemma 4 interpreted those patterns into a human-readable
developer fingerprint.
"""
            )