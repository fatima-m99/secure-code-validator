\# 🛡️ Secure Code Validator (AI Enhanced)



Secure Code Validator یک ابزار \*\*تحلیل امنیتی کد پایتون\*\* است که از ترکیب \*\*Basic Static Analysis\*\* و \*\*AI-Enhanced Analysis\*\* برای ارزیابی ریسک کد استفاده می‌کند.  

این پروژه با \*\*Streamlit\*\* ساخته شده و کاملاً تعاملی است.



---



\## 🚀 قابلیت‌ها



1\. \*\*ورود کد دستی یا آپلود فایل `.py`\*\*  

&nbsp;  - کاربر می‌تواند کد پایتون را در TextArea وارد کند یا فایل `.py` را آپلود کند.



2\. \*\*تحلیل امنیتی Basic + AI\*\*  

&nbsp;  - بررسی static برای یافتن مشکلات متداول امنیتی  

&nbsp;  - تحلیل هوش مصنوعی برای بررسی دقیق‌تر و ارائه توصیه‌ها



3\. \*\*نمایش Risk Level با رنگ‌بندی\*\*  

&nbsp;  - Low → سبز 🟢  

&nbsp;  - Medium → زرد 🟡  

&nbsp;  - High → قرمز 🔴



4\. \*\*Gauge Chart نیمه‌دایره‌ای (Speedometer)\*\*  

&nbsp;  - نمایش بصری ریسک کد با رنگ و عدد



5\. \*\*دانلود گزارش\*\*  

&nbsp;  - خروجی به فرمت TXT و JSON برای اشتراک‌گذاری یا آرشیو  



---



\## 🖥️ نصب و اجرا



\### پیش‌نیازها

\- Python 3.10+  

\- Streamlit  

\- Plotly



```bash

pip install streamlit plotly

اجرای پروژه

bash

Copy code

python -m streamlit run app.py

صفحه وب باز می‌شود و می‌توانید کد را وارد کنید یا فایل آپلود کنید



روی Run Security Analysis کلیک کنید



گزارش و Gauge Chart نمایش داده می‌شود



دکمه دانلود برای ذخیره TXT یا JSON



📂 نمونه فایل تست

برای بررسی سریع، می‌توانید از دو نمونه فایل .py استفاده کنید:



example\_low\_risk.py → کد با ریسک کم



example\_high\_risk.py → کد با ریسک بالا



🔧 ساختار پروژه

css

Copy code

secure-code-validator/

│

├─ app.py

├─ utils/

│  ├─ security\_checks.py

│  └─ ai\_analysis.py

├─ requirements.txt

└─ README.md

📸 نمایش نمونه



Gauge Chart نشان‌دهنده ریسک کد



💡 تکنولوژی‌ها

Python



Streamlit



Plotly



AI-powered code analysis



⚡ نکات حرفه‌ای

مناسب کسب‌وکارها و توسعه‌دهندگان برای بررسی ریسک کد



پروژه کاربردی برای رزومه و نمونه کار



قابلیت گسترش برای تحلیل پیشرفته‌تر یا چند زبان



📝 لایسنس

این پروژه تحت MIT License ارائه شده است.

