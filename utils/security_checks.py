from pygments import lex
from pygments.lexers import PythonLexer

def basic_analysis(code):
    """
    تحلیل خیلی ساده و اولیه برای پیدا کردن الگوهای خطرناک
    """
    warnings = []

    dangerous_patterns = {
        "eval": "استفاده از eval خطرناک است.",
        "exec": "استفاده از exec می‌تواند منجر به اجرا شدن کد مخرب شود.",
        "os.system": "استفاده از os.system ممکن است آسیب‌پذیر باشد.",
        "subprocess": "ماژول subprocess اگر درست استفاده نشود خطرناک است.",
    }

    for token_type, token_value in lex(code, PythonLexer()):
        for pattern in dangerous_patterns.keys():
            if pattern in token_value:
                warnings.append(f"⚠️ {dangerous_patterns[pattern]} → «{pattern}» پیدا شد.")

    if not warnings:
        return "هیچ الگوی خطرناکی یافت نشد."

    return "\n".join(warnings)
