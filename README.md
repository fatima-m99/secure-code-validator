\# Secure Code Validator (MVP)



🛡️ \*\*Secure Code Validator\*\* is a simple web application to perform static security analysis on Python code.  

This MVP helps identify potentially dangerous code patterns and provides warnings to prevent common security risks.



---



\## Features



\- Detects use of potentially unsafe functions and modules:

&nbsp; - `eval`, `exec`

&nbsp; - `os.system`, `subprocess`

&nbsp; - `open`, `os.remove`

&nbsp; - `pickle`, `ctypes`

\- Provides immediate feedback in a user-friendly Streamlit web interface.

\- Lightweight, project-based, ideal for showcasing in a portfolio.



---



\## Installation



1\. \*\*Clone the repository\*\* or download the project.

2\. \*\*Create and activate a Conda environment\*\*:



```bash

conda create -n secure-ai python=3.11

conda activate secure-ai



