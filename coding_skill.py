def handle(text):
    t = text.lower()
    if "debug" in t or "error" in t:
        return f"Debugger: Paste full error + code. Check: 1) Indentation 2) Imports 3) Print variables. Your error: {text}"
    if "convert" in t:
        return "Converter: Python -> Arduino C++: print() -> Serial.println(), input() -> Serial.read(). Paste code and I convert."
    if "github" in t:
        return "GitHub Autopilot: git add . && git commit -m 'msg' && git push"
    if "explain" in t:
        return f"Explainer: {text} -> Paste code for line-by-line explain."
    return f"Code Writer for: {text}\n```python\n# MASS generated\nprint('Hello from MASS')\n```\nRun it, tell MASS the error if any."
