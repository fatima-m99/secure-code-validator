import streamlit as st
from utils.security_checks import basic_analysis

# Configure the Streamlit web page
st.set_page_config(page_title="Secure Code Validator", page_icon="🛡️")

# Web app title
st.title("🛡️ Secure Code Validator (MVP)")

# Instructions for the user
st.write("Enter Python code below to perform a basic security check.")

# Text area for user to input Python code
code_input = st.text_area("Python code:", height=250)

# Button to trigger security analysis
if st.button("Run Security Analysis"):
    if not code_input.strip():
        st.warning("Please enter some code to analyze.")
    else:
        # Perform basic security analysis
        result = basic_analysis(code_input)
        st.success("Analysis completed!")
        st.write(result)
