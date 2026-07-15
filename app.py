import streamlit as st
import re
import os
from modules.language_detector import detect_language
#test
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
        st.success("✅ Analysis Started!")

        st.markdown("## 🧬 DevDNA Report")

        st.metric("Language", language)
        st.metric("Risk Level", "Medium")

        st.write("### 🔍 Issues Found")

        # Loop Analysis
        if "for" in code or "while" in code:
            st.write("🔁 Loop Logic: Loop usage detected. Check complexity.")
        else:
            st.write("✅ Loop Logic: No loops detected.")


        # Variable Naming
        if "int n" in code:
            st.write("⚠️ Variable Naming: Variable 'n' is not descriptive.")
        else:
            st.write("✅ Variable Naming: Naming looks good.")


        # Condition Analysis
        if "&&" in code or "if" in code:
            st.write("⚠️ Boundary Conditions: Multiple conditions found. Review edge cases.")
        else:
            st.write("✅ Boundary Conditions: No major condition issues.")


        # Function Count
        function_count = len(
            re.findall(
                r'\b(?:int|void|float|double|char)\s+\w+\s*\([^)]*\)\s*\{',
                code
            )
        )


        st.write("### 📊 Code Statistics")
        st.write(f"🔹 Function Count: {function_count}")
        # ==============================
        # Performance Analysis
        # ==============================

        loop_count = code.count("for") + code.count("while")

        # Time Complexity
        if loop_count == 0:
            time_complexity = "O(1)"
        elif loop_count == 1:
            time_complexity = "O(n)"
        elif loop_count == 2:
            time_complexity = "O(n²)"
        else:
            time_complexity = "O(n³)"

        # Space Complexity
        if "][" in code:
            space_complexity = "O(n²)"
        elif "[" in code:
            space_complexity = "O(n)"
        else:
            space_complexity = "O(1)"

        st.write("### ⚡ Performance Analysis")
        st.write(f"⏱️ Estimated Time Complexity: **{time_complexity}**")
        st.write(f"💾 Estimated Space Complexity: **{space_complexity}**")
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
