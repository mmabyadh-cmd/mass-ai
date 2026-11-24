import requests, urllib.parse
def handle(text):
    q = text
    for p in ["search ", "google "]:
        if q.lower().startswith(p):
            q = q[len(p):]
    try:
        import wikipedia
        s = wikipedia.summary(q, sentences=2)
        return f"[Search + Wikipedia] {s}\nSource: https://en.wikipedia.org/wiki/{urllib.parse.quote(q)}"
    except Exception:
        pass
    try:
        r = requests.get(f"https://api.duckduckgo.com/?q={urllib.parse.quote(q)}&format=json", timeout=8).json()
        if r.get("AbstractText"):
            return f"[Search] {r['AbstractText']} Source: {r.get('AbstractURL')}"
    except Exception as e:
        return f"Search offline for '{q}'. Error: {e}"
    return f"Searched '{q}'. Add NEWS/WEATHER keys in .env for live weather/news/gold/crypto."
