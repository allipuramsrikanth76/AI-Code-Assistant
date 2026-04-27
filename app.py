import streamlit as st
from services.code_suggester import suggest_code
from services.code_explainer import explain_code
from services.debugger import debug_code
from utils.formatter import format_code

st.set_page_config(page_title="AI Code Assistant", layout="wide")

st.title("💻 AI Code Assistant (Copilot Lite)")

option = st.selectbox(
    "Choose Feature",
    ["Code Completion", "Explain Code", "Debug Code"]
)

code_input = st.text_area("Enter your code:", height=300)

if st.button("Run AI"):
    if code_input.strip() == "":
        st.warning("Please enter code")
    else:
        with st.spinner("Thinking..."):

            if option == "Code Completion":
                result = suggest_code(code_input)

            elif option == "Explain Code":
                result = explain_code(code_input)

            elif option == "Debug Code":
                result = debug_code(code_input)

            formatted = format_code(result)

        st.subheader("Result:")
        st.code(formatted, language="python")