# utils/ai_analysis.py

import re

def ai_based_analysis(code):
    """
    Enhanced AI-style static analysis of Python code.
    Returns a multi-line report with detected risky patterns and an overall risk level.
    """
    risk_score = 0
    report_lines = []

    # risk dictionary: pattern -> weight
    risky_patterns = {
        "eval": 3,
        "exec": 3,
        "os.system": 2,
        "subprocess": 2,
        "open": 1,
        "os.remove": 2,
        "pickle": 2,
        "ctypes": 3
    }

    # Detect patterns and accumulate score
    for pattern, weight in risky_patterns.items():
        # use word-boundary and escape pattern
        if re.search(r"\b" + re.escape(pattern) + r"\b", code):
            risk_score += weight
            report_lines.append(f"⚠️ Detected risky pattern: '{pattern}' (weight={weight})")

    # Add simple contextual hints
    if "eval(" in code or "exec(" in code:
        report_lines.append(
            "💡 Hint: Avoid eval/exec. Consider parsing or whitelisting input, or using safer alternatives."
        )

    if "pickle" in code:
        report_lines.append(
            "💡 Hint: Avoid pickle with untrusted data. Prefer json or secure serializers."
        )

    # Overall risk classification
    if risk_score == 0:
        overall = "✅ Overall Risk: Low"
    elif risk_score < 4:
        overall = "⚠️ Overall Risk: Medium"
    else:
        overall = "🚨 Overall Risk: High"

    report_lines.append(overall)
    return "\n".join(report_lines)
