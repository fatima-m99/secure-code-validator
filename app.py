# app.py

import streamlit as st
from utils.security_checks import basic_analysis
from utils.ai_analysis import ai_based_analysis

st.set_page_config(page_title="Secure Code Validator", page_icon="🛡️")
st.title("🛡️ Secure Code Validator (AI Enhanced)")

st.write("Enter Python code below to run both basic static checks and AI-enhanced analysis.")

code_input = st.text_area("Python code:", height=300)

if st.button("Run Security Analysis"):
    if not code_input.strip():
        st.warning("Please enter some code to analyze.")
    else:
        st.success("Analysis completed!")

        # Basic static analysis
        st.subheader("Basic Static Analysis")
        st.write(basic_analysis(code_input))

        # AI-enhanced analysis (scoring + hints)
        st.subheader("AI-Enhanced Analysis")
        st.write(ai_based_analysis(code_input))
