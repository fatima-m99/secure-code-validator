import streamlit as st
from utils.security_checks import basic_analysis
from utils.ai_analysis import ai_based_analysis
import json
import plotly.graph_objects as go

st.set_page_config(page_title="Secure Code Validator", page_icon="🛡️")
st.title("🛡️ Secure Code Validator (AI Enhanced)")
st.markdown("""
### 🔐 AI-Powered Secure Code Validator
Analyze Python code using static rules + AI reasoning.  
Useful for developers, cybersecurity learners, and code reviewers.
""")

# --- Upload File Section ---
st.subheader("🔧 Provide Code for Analysis")

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("Upload a .py file", type="py")
    if uploaded_file is not None:
        code_input = uploaded_file.read().decode("utf-8")
        st.text_area("Code from uploaded file:", value=code_input, height=300)

with col2:
    code_input = st.text_area("Or paste Python code here:", height=300)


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

        # --- Basic Analysis ---
        st.subheader("🔍 Basic Static Analysis")
        basic_result = basic_analysis(code_input)
        st.code(basic_result)

        # --- AI-enhanced analysis ---
        st.subheader("🤖 AI-Enhanced Analysis")
        ai_result = ai_based_analysis(code_input)
        last_line = ai_result.split("\n")[-1]
        st.markdown(colorize_risk(last_line), unsafe_allow_html=True)
        for d in ai_result.split("\n")[:-1]:
            st.markdown(f"• {d}")

        # --- Gauge Risk Visualization ---
        st.subheader("📊 Risk Gauge")

        # map overall risk to numeric value
        if "Low" in last_line:
            risk_value = 1
        elif "Medium" in last_line:
            risk_value = 2
        else:  # High
            risk_value = 3

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk_value,
            number={'suffix': " Risk"},
            gauge={
                'axis': {'range': [0, 3], 'tickvals':[0,1,2,3], 'ticktext':['0','Low','Medium','High']},
                'bar': {'color': "#D82E2F" if risk_value==3 else "#F4C430" if risk_value==2 else "#1FAA59"},
                'steps': [
                    {'range': [0, 1], 'color': "#1FAA59"},
                    {'range': [1, 2], 'color': "#F4C430"},
                    {'range': [2, 3], 'color': "#D82E2F"}
                ],
                'threshold': {
                    'line': {'color': "black", 'width': 4},
                    'thickness': 0.75,
                    'value': risk_value
                }
            }
        ))

        fig.update_layout(height=300)
        st.plotly_chart(fig)

        # --- Download Section ---
        st.subheader("💾 Download Report")

        # TXT
        full_report_txt = f"--- Basic Analysis ---\n{basic_result}\n\n--- AI Analysis ---\n{ai_result}"
        st.download_button(
            label="Download TXT",
            data=full_report_txt,
            file_name="secure_code_report.txt",
            mime="text/plain"
        )

        # JSON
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


st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; font-size:13px; opacity:0.7;'>"
    "Built by Fatima • AI & Security Enthusiast"
    "</p>",
    unsafe_allow_html=True
)
