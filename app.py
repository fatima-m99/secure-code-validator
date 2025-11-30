import streamlit as st
from utils.security_checks import basic_analysis

st.set_page_config(page_title="Secure Code Validator", page_icon="🛡️")

st.title("🛡️ Secure Code Validator (MVP)")

st.write("کد پایتون را وارد کنید تا یک بررسی امنیتی اولیه انجام شود.")

code_input = st.text_area("کد پایتون:", height=250)

if st.button("تحلیل امنیتی"):
    if not code_input.strip():
        st.warning("لطفاً کد وارد کنید.")
    else:
        result = basic_analysis(code_input)
        st.success("تحلیل انجام شد!")
        st.write(result)
