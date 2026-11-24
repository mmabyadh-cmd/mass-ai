try:
    import pyttsx3
    _engine = pyttsx3.init()
except Exception as e:
    _engine = None
    print("Voice engine not ready:", e)

def speak(text):
    print(f"[VOICE] {text}")
    if _engine:
        try:
            _engine.say(text)
            _engine.runAndWait()
        except:
            pass

def listen():
    try:
        import speech_recognition as sr
        r = sr.Recognizer()
        with sr.Microphone() as src:
            print("Listening...")
            audio = r.listen(src, timeout=5)
            return r.recognize_google(audio)
    except Exception:
        return input("Type (mic fallback) > ")
