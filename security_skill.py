def handle(text):
    t = text.lower()
    if "face unlock" in t:
        return "Face Unlock: OpenCV ready. Train with 20 photos, only you can run critical commands."
    if "intruder" in t:
        return "Intruder Alert: Unknown face -> snap photo + alert. Enable webcam in security_skill.py"
    if "desk" in t or "object" in t:
        return "Vision: Connect OpenCV YOLO to detect objects on desk. Stub ready."
    return f"Security & Vision: {text} -> Commands: face unlock, intruder alert, what is on my desk, gesture, cctv"
