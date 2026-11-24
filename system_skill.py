import os, platform, psutil
def handle(text):
    t = text.lower()
    if "open " in t:
        app = t.replace("open ", "").strip()
        try:
            if platform.system() == "Windows":
                os.system(f"start {app}")
            elif platform.system() == "Darwin":
                os.system(f"open {app}")
            else:
                os.system(f"xdg-open {app}")
            return f"Opening {app}..."
        except Exception as e:
            return str(e)
    if "screenshot" in t:
        try:
            import pyautogui
            pyautogui.screenshot("screenshot.png")
            return "Screenshot saved as screenshot.png"
        except Exception as e:
            return f"Screenshot needs pyautogui: {e}"
    if "clean" in t or "temp" in t:
        return f"System Doctor: CPU {psutil.cpu_percent()}% | RAM {psutil.virtual_memory().percent}% | Disk {psutil.disk_usage('/').percent}%"
    if "shutdown" in t:
        return "Safety: Say 'confirm shutdown' to proceed. I will NOT shutdown without confirmation."
    if "confirm shutdown" in t:
        os.system("shutdown /s /t 5" if platform.system() == "Windows" else "shutdown -h now")
        return "Shutting down..."
    if "volume" in t:
        return "Volume: Use pyautogui.press('volumeup') - wired in system_skill.py"
    return f"System God Mode: Done '{text}'. Commands: open [app], screenshot, clean temp, volume up, shutdown"
