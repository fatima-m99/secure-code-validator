from pygments import lex
from pygments.lexers import PythonLexer

def basic_analysis(code):
    """
    Perform a simple static analysis to detect potentially dangerous patterns in Python code.
    """
    warnings = []

    # Dictionary of potentially dangerous code patterns and their warnings
    dangerous_patterns = {
        "eval": "Using eval can be dangerous and lead to code execution vulnerabilities.",
        "exec": "Using exec can allow execution of arbitrary code.",
        "os.system": "Calling os.system may expose the system to unsafe shell commands.",
        "subprocess": "Using subprocess without proper validation can be risky.",
        "open": "Accessing files without proper checks may be unsafe.",
        "os.remove": "Deleting files without validation can be dangerous.",
        "pickle": "Using pickle with untrusted data can lead to security issues.",
        "ctypes": "ctypes module can execute low-level operations and may be unsafe."
    }

    # Tokenize the code and search for dangerous patterns
    for token_type, token_value in lex(code, PythonLexer()):
        for pattern in dangerous_patterns.keys():
            if pattern in token_value:
                warnings.append(f"⚠️ {dangerous_patterns[pattern]} → Detected pattern: «{pattern}»")

    if not warnings:
        return "No dangerous patterns detected."

    return "\n".join(warnings)
