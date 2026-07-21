import streamlit as st
import re
import requests

from modules.language_detector import detect_language
from modules.complexity import (
    estimate_time_complexity,
    estimate_space_complexity
)
from modules.algorithm_detector import detect_algorithm
from modules.genome import generate_genome


def get_ai_review(code):
    prompt = f"""
You are an AI code review assistant inside DevDNA.

Analyze this code and provide intelligent insights based on:

1. Code quality
2. Possible bugs or logic issues
3. Improvement suggestions

Code:
{code}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma3:1b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]
st.set_page_config(
    page_title="DevDNA",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 DevDNA")

st.subheader("Every Developer Has a Pattern. Discover Yours.")

st.write(
    "Upload your code and let DevDNA analyze your coding patterns."
)

uploaded_file = st.file_uploader(
    "Upload your code",
    type=["c", "cpp", "py"]
)

code = st.text_area(
    "Or Paste Your Code Here",
    height=250
)
if "analyzed_code" not in st.session_state:
    st.session_state.analyzed_code = ""

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.info("📂 Upload your C, C++ or Python code")

with col2:
    st.info("🧬 AI will analyze your coding patterns")


if st.button("Analyze"):

    if uploaded_file is not None:
        code = uploaded_file.read().decode("utf-8")

    if uploaded_file:
        language = detect_language(uploaded_file.name, code)
    else:
        language = detect_language("", code)

    if code.strip() == "":
        st.warning("⚠ Please upload a file or paste your code first.")

    else:
        st.session_state.analyzed_code = code
        st.success("✅ Analysis Started!")

        st.markdown("## 🧬 DevDNA Report")

        st.metric("Language", language)

        st.write("### 🔍 Issues Found")

        issues_found = False

        # Loop Analysis
        loop_count = len(re.findall(r'\b(for|while)\b', code))

        if loop_count >= 2:
            st.write("⚠️ Nested Loop: Multiple loops detected. Complexity may increase.")
            issues_found = True

        elif loop_count == 1:
            st.write("🔁 Loop Logic: Single loop detected.")

        else:
            st.write("✅ Loop Logic: No loops detected.")


        # Variable Naming Analysis
        bad_names = re.findall(
            r'\b(?:int|float|double|char)\s+([a-z])\b',
            code
        )

        if bad_names:
            st.write(
                f"⚠️ Variable Naming: Short variable names found ({', '.join(bad_names)})."
            )
            issues_found = True

        else:
            st.write("✅ Variable Naming: Naming looks good.")


        # Condition Analysis
        condition_count = len(re.findall(
            r'\b(if|else|elif)\b|&&|\|\||==|!=|>=|<=',
            code
        ))

        if condition_count >= 3:
            st.write("⚠️ Boundary Conditions: Multiple decision points found.")
            issues_found = True

        elif condition_count > 0:
            st.write("🔍 Boundary Conditions: Some decision logic detected.")

        else:
            st.write("✅ Boundary Conditions: No complex conditions found.")


        # Long Code Analysis
        line_count = len(code.splitlines())

        if line_count > 50:
            st.write("⚠️ Code Length: Large function/code block detected.")
            issues_found = True


        if not issues_found:
            st.success("✅ No major issues detected.")
        
        # Function Count
        function_count = len(
            re.findall(
                r'\b(?:int|void|float|double|char)\s+\w+\s*\([^)]*\)\s*\{',
                code
            )
        )
        algorithm = detect_algorithm(code)

        st.write("### 🧠 Detected Algorithm")
        st.success(f"✔ {algorithm}")
        
        st.write("### 📊 Code Statistics")
        st.write(f"🔹 Function Count: {function_count}")
        # ==============================
        # Performance Analysis
        # ===============================

        time_complexity = estimate_time_complexity(code)

        space_complexity = estimate_space_complexity(code)

        st.write("### ⚡ Performance Analysis")

        if algorithm == "Insertion Sort":
            time_complexity = "O(n²)"
            space_complexity = "O(1)"

        elif algorithm == "Bubble Sort":
            time_complexity = "O(n²)"
            space_complexity = "O(1)"

        elif algorithm == "Selection Sort":
            time_complexity = "O(n²)"
            space_complexity = "O(1)"

        elif algorithm == "Linear Search":
            time_complexity = "O(n)"
            space_complexity = "O(1)"

        elif algorithm == "Binary Search":
            time_complexity = "O(log n)"
            space_complexity = "O(1)"

        else:
            time_complexity = estimate_time_complexity(code)
            space_complexity = estimate_space_complexity(code)

        st.write(f"⏱️ Estimated Time Complexity: **{time_complexity}**")
        st.write(f"💾 Estimated Space Complexity: **{space_complexity}**")

        # ==============================
        # Developer Genome
        # ==============================

        genome = generate_genome(code)

        st.write("### 🧬 Developer Genome")

        st.write(f"🔹 Functions : {genome['functions']}")
        st.write(f"🔹 Variables : {genome['variables']}")
        st.write(f"🔹 Loops : {genome['loops']}")
        st.write(f"🔹 Conditions : {genome['conditions']}")
        st.write(f"🔹 Comments : {genome['comments']}")
        st.write(f"🔹 Lines of Code : {len(code.splitlines())}")


        # Risk Level

        if genome["loops"] >= 5 or genome["conditions"] >= 5:
            risk = "High"

        elif genome["loops"] >= 3 or genome["conditions"] >= 3:
            risk = "Medium"

        else:
            risk = "Low"

        st.metric("Risk Level", risk)
    
        # ==============================
        # DevDNA Score
        # ==============================

        readability = 25
        efficiency = 25
        maintainability = 25
        documentation = 25

        # Readability
        if "int n" in code:
            readability -= 5

        # Efficiency
        loop_count = code.count("for") + code.count("while")
        if loop_count >= 2:
            efficiency -= 5

        # Maintainability
        if function_count <= 1:
            maintainability -= 5

        # Documentation
        if "//" not in code and "/*" not in code:
            documentation -= 10

        # Total Score
        score = readability + efficiency + maintainability + documentation

        st.write("### 🧬 DevDNA Score")

        st.progress(score / 100)

        st.metric("Overall Score", f"{score}/100")

        st.write("#### 📊 Category Breakdown")

        st.write(f"📖 Readability: {readability}/25")
        st.write(f"⚡ Efficiency: {efficiency}/25")
        st.write(f"🛠 Maintainability: {maintainability}/25")
        st.write(f"📝 Documentation: {documentation}/25")

        if score >= 90:
            st.success("🌟 Excellent Code Quality!")
        elif score >= 75:
            st.info("👍 Good Code Quality.")
        elif score >= 50:
            st.warning("⚠️ Average Code Quality. Needs Improvement.")
        else:
            st.error("❌ Poor Code Quality. Refactoring Recommended.")
       
# ==============================
# AI Code Review
# ==============================

st.write("### 🤖 AI Code Review")

if st.button("Get AI Review"):

    if st.session_state.analyzed_code.strip() == "":
        st.warning("⚠️ Please click Analyze first.")

    else:
        with st.spinner("🤖 Gemma is reviewing your code..."):

            try:
                review = get_ai_review(
                    st.session_state.analyzed_code
                )

                st.write(review)

            except Exception as e:
                st.error(f"AI Review Error: {e}")