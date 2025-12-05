# 🛡️ Secure Code Validator (AI Enhanced)

Secure Code Validator is a **Python code security analysis tool** that combines **Basic Static Analysis** with **AI-Enhanced Analysis** to evaluate the risk level of your code.  
The project is built with **Streamlit** and provides a fully interactive experience.

---

## 🚀 Features

1. **Manual code input or `.py` file upload**  
   - Users can either paste Python code into the TextArea or upload a `.py` file.

2. **Basic + AI Security Analysis**  
   - Static checks for common security issues  
   - AI-powered analysis for more advanced evaluation and recommendations

3. **Risk Level Display with Color Coding**  
   - Low → Green 🟢  
   - Medium → Yellow 🟡  
   - High → Red 🔴

4. **Semi-Circle Gauge Chart (Speedometer style)**  
   - Visual representation of the code risk with both color and number

5. **Downloadable Report**  
   - Output in TXT and JSON formats for sharing or archiving  

---

## 🖥️ Installation & Running the Project

### Prerequisites
- Python 3.10+  
- Streamlit  
- Plotly

```bash
pip install streamlit plotly

Run the Project
python -m streamlit run app.py


A web page will open, allowing you to enter code or upload a file

Click Run Security Analysis

Both textual analysis and the Gauge Chart will be displayed

Download buttons are available to save TXT or JSON reports

📂 Sample Test Files

For quick testing, you can use two sample .py files:

example_low_risk.py → code with low risk

example_high_risk.py → code with high risk

🔧 Project Structure
secure-code-validator/
│
├─ app.py
├─ utils/
│  ├─ security_checks.py
│  └─ ai_analysis.py
├─ requirements.txt
└─ README_en.md

📸 Sample Output


The Gauge Chart visually shows the risk level of the code.

💡 Technologies Used

Python

Streamlit

Plotly

AI-powered code analysis

⚡ Professional Notes

Suitable for businesses and developers to quickly evaluate code security

Practical project for portfolio and resume

Easily extendable for more advanced analysis or multiple languages

📝 License

This project is released under the MIT License.