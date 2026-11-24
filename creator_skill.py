def handle(text):
    t = text.lower()
    if "website" in t:
        return f"Website Builder: {text} -> Hero + About + Projects + Contact. Ask 'generate website html' for full file."
    if "thumbnail" in t or "poster" in t or "logo" in t:
        return f"Creator: {text} -> Tell colors/style, MASS makes Pillow poster template."
    if "github" in t:
        return "GitHub Autopilot: git add .; git commit -m 'MASS update'; git push"
    return f"Creator Lab: {text} -> Commands: website, video edit, thumbnail, logo, github commit"
def github_autopilot(msg):
    return f"git add . && git commit -m '{msg}' && git push"
