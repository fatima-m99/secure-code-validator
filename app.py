import streamlit as st
from utils.security_checks import basic_analysis
from utils.ai_analysis import ai_based_analysis
import json

st.set_page_config(page_title="Secure Code Validator", page_icon="🛡️")
st.title("🛡️ Secure Code Validator (AI Enhanced)")

st.subheader("📁 Or Upload a Python File")
uploaded_file = st.file_uploader("Choose a Python file (.py)", type="py")

if uploaded_file is not None:
    # Read file content
    code_input = uploaded_file.read().decode("utf-8")
    st.text_area("Python code from file:", value=code_input, height=300)


st.write("Enter Python code below to run both basic static checks and AI-enhanced analysis.")

code_input = st.text_area("Python code:", height=300)

def colorize_risk(result: str):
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

        # Basic analysis
        st.subheader("🔍 Basic Static Analysis")
        basic_result = basic_analysis(code_input)
        st.code(basic_result)

        # AI-enhanced analysis
        st.subheader("🤖 AI-Enhanced Analysis")
        ai_result = ai_based_analysis(code_input)
        last_line = ai_result.split("\n")[-1]
        st.markdown(colorize_risk(last_line), unsafe_allow_html=True)
        for d in ai_result.split("\n")[:-1]:
            st.markdown(f"• {d}")

        # ---------- Download Section ----------
        st.subheader("💾 Download Report")

        # Prepare TXT report
        full_report_txt = f"--- Basic Analysis ---\n{basic_result}\n\n--- AI Analysis ---\n{ai_result}"
        st.download_button(
            label="Download TXT",
            data=full_report_txt,
            file_name="secure_code_report.txt",
            mime="text/plain"
        )

        # Prepare JSON report
        report_json = {
            "basic_analysis": basic_result,
            "ai_analysis": ai_result
        }
        st.download_button(
            label="Download JSON",
            data=json.dumps(report_json, indent=4),
            file_name="secure_code_report.json",
            mime="application/json"
        )
