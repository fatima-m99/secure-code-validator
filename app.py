# app.py

import streamlit as st
from utils.security_checks import basic_analysis
from utils.ai_analysis import ai_based_analysis

st.set_page_config(page_title="Secure Code Validator", page_icon="🛡️")
st.title("🛡️ Secure Code Validator (AI Enhanced)")

st.write("Enter Python code below to run both basic static checks and AI-enhanced analysis.")

code_input = st.text_area("Python code:", height=300)

def colorize_risk(result: str):
    """Convert risk level text into colored Streamlit HTML."""
    if "Overall Risk: Low" in result:
        return f"<p style='color: #1FAA59; font-weight: bold;'>🟢 Overall Risk: Low</p>"
    if "Overall Risk: Medium" in result:
        return f"<p style='color: #F4C430; font-weight: bold;'>🟡 Overall Risk: Medium</p>"
    if "Overall Risk: High" in result:
        return f"<p style='color: #D82E2F; font-weight: bold;'>🔴 Overall Risk: High</p>"
    return result

if st.button("Run Security Analysis"):
    if not code_input.strip():
        st.warning("Please enter some code to analyze.")
    else:
        st.success("Analysis completed!")

        # Basic static analysis
        st.subheader("🔍 Basic Static Analysis")
        st.code(basic_analysis(code_input))

        # AI-enhanced analysis
        st.subheader("🤖 AI-Enhanced Analysis")

        ai_result = ai_based_analysis(code_input)

        # Extract last line (risk level)
        last_line = ai_result.split("\n")[-1]
        risk_html = colorize_risk(last_line)
        st.markdown(risk_html, unsafe_allow_html=True)

        # show individual findings (except last line)
        details = ai_result.split("\n")[:-1]
        for d in details:
            st.markdown(f"• {d}")
