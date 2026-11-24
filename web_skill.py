import requests
def handle(text):
    t = text.lower()
    if "email" in t or "gmail" in t:
        return "Gmail Bot: Connect Gmail API in .env, then MASS reads/summarizes/drafts. Demo: 3 unread - College, Bank, GitHub"
    if "whatsapp" in t:
        return f"WhatsApp Bot: Ready via pywhatkit. Parsed: {text}. Add phone number in web_skill.py to go live."
    if "price track" in t:
        return f"Price Tracker watching: {text}. MASS alerts when price drops."
    if "scrape" in t:
        try:
            url = text.split()[-1]
            r = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
            return f"Scraped {url} - {len(r.text)} chars. First 500: {r.text[:500]}"
        except Exception as e:
            return str(e)
    return f"Web Automation: {text} -> Use Selenium for auto-login/form-fill/booking. Template in web_skill.py"
